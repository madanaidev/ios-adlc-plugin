"""Transactional host-driven workflow and external-effect journal (Python 3.10+)."""
import hashlib
import json
import re
import sqlite3
import uuid
from contextlib import contextmanager
from pathlib import Path
from adlc import atomic, parse_figma,parse_source
from validate_artifacts import load, validate_schema, validate_bundle

DEPENDENCIES = {
    'design': (), 'requirements': ('design',), 'srs': ('requirements',),
    'jira': ('srs',), 'codebase': ('srs',), 'architecture': ('codebase',),
    'implementation': ('architecture',), 'unit-tests': ('implementation',),
    'ui-tests': ('implementation',), 'xcode': ('unit-tests','ui-tests'),
    'review': ('jira','xcode'), 'github': ('review',),
}
OUTPUTS = {
    'design':['design-model.json'], 'requirements':['requirements.json'],
    'srs':['SRS.md','srs-model.json','jira-plan.json','traceability.json'],
    'jira':['jira-plan.json','traceability.json','jira-receipts.json'],
    'codebase':['codebase-report.md'], 'architecture':['architecture.md'],
    'implementation':['implementation.json'], 'unit-tests':['unit-tests.json'],
    'ui-tests':['ui-tests.json'], 'xcode':['xcode-receipt.json'],
    'review':['review.json'], 'github':['github-receipt.json'],
}

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class RunStore:
    def __init__(self, directory):
        self.root=Path(directory).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.db=sqlite3.connect(self.root/'run.sqlite3', timeout=5, isolation_level=None)
        self.db.row_factory=sqlite3.Row
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('PRAGMA synchronous=FULL')
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS phases(name TEXT PRIMARY KEY, status TEXT NOT NULL,
          nonce TEXT, outputs TEXT NOT NULL DEFAULT '[]', evidence TEXT NOT NULL DEFAULT '[]',
          issues TEXT NOT NULL DEFAULT '[]');
        CREATE TABLE IF NOT EXISTS effects(marker TEXT PRIMARY KEY, service TEXT NOT NULL,
          target TEXT NOT NULL, payload_hash TEXT NOT NULL, state TEXT NOT NULL,
          receipt TEXT, search_receipt TEXT);
        CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT,
          at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
          kind TEXT NOT NULL, detail TEXT NOT NULL);
        ''')
    def close(self): self.db.close()
    @contextmanager
    def transaction(self):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            yield
            self.db.execute('COMMIT')
        except BaseException:
            self.db.execute('ROLLBACK'); raise
    def event(self, kind, detail):
        self.db.execute('INSERT INTO events(kind,detail) VALUES (?,?)',(kind,json.dumps(detail,sort_keys=True)))
    def initialized(self):
        if not self.db.execute("SELECT 1 FROM metadata WHERE key='input'").fetchone():
            raise ValueError('Initialize this run first')
    def init(self, url, repository):
        inputs={'figma':parse_source(url),'repository':str(Path(repository).resolve())}
        with self.transaction():
            existing=self.db.execute("SELECT value FROM metadata WHERE key='input'").fetchone()
            if existing:
                if json.loads(existing[0]) != inputs: raise ValueError('Run already belongs to another input/repository')
            else:
                self.db.execute('INSERT INTO metadata VALUES (?,?)',('input',json.dumps(inputs)))
                self.db.execute('INSERT INTO metadata VALUES (?,?)',('runId','ADLC-'+uuid.uuid4().hex))
                for name in DEPENDENCIES: self.db.execute('INSERT INTO phases(name,status) VALUES (?,?)',(name,'pending'))
                self.event('initialized',inputs)
        return self.snapshot()
    def snapshot(self):
        self.initialized()
        meta={r['key']:json.loads(r['value']) if r['key']=='input' else r['value'] for r in self.db.execute('SELECT * FROM metadata')}
        phases={r['name']:{'status':r['status'],'evidence':json.loads(r['evidence']),
            'outputs':[x['path'] for x in json.loads(r['outputs'])], 'issues':json.loads(r['issues'])} for r in self.db.execute('SELECT * FROM phases')}
        result={'schemaVersion':'1.0','runId':meta['runId'],'input':meta['input'],'phases':phases}
        validate_schema('adlc-run',result)
        return result
    def phase(self,name):
        self.initialized()
        if name not in DEPENDENCIES: raise ValueError('Unknown phase')
        return self.db.execute('SELECT * FROM phases WHERE name=?',(name,)).fetchone()
    def check_outputs(self,name):
        row=self.phase(name)
        for output in json.loads(row['outputs']):
            path=self.safe_path(output['path'])
            if not path.is_file() or digest(path)!=output['sha256']:
                raise ValueError('Stale or missing snapshot: '+output['path'])
            current=output.get('current')
            if current and (not self.safe_path(current).is_file() or digest(self.safe_path(current))!=output['sha256']):
                raise ValueError('Stale current output: '+current+'; invalidate its producing phase')
        if name in ('unit-tests','ui-tests'):
            from runtime_contract import for_store
            for_store(self).validate_test_manifest(self.snapshot()['input']['repository'],load(self.safe_path(OUTPUTS[name][0])))
    def safe_path(self,relative):
        p=Path(relative)
        if p.is_absolute() or '..' in p.parts: raise ValueError('Artifact path must stay inside run directory')
        result=(self.root/p).resolve()
        if not result.is_relative_to(self.root): raise ValueError('Artifact symlink escapes run directory')
        return result
    def begin(self,name):
        with self.transaction():
            row=self.phase(name)
            from quality_policy import before_begin
            before_begin(self,name)
            if row['status'] in ('passed','running'): raise ValueError('Phase already passed or has an active writer')
            for parent in DEPENDENCIES[name]:
                if self.phase(parent)['status']!='passed': raise ValueError('Unmet dependency: '+parent)
                self.check_outputs(parent)
            nonce=uuid.uuid4().hex
            self.db.execute("UPDATE phases SET status='running',nonce=?,issues='[]' WHERE name=?",(nonce,name))
            self.event('phase-start',{'phase':name,'nonce':nonce})
        return {'phase':name,'nonce':nonce,'requiredOutputs':OUTPUTS[name],'dependsOn':DEPENDENCIES[name]}
    def gate(self,name):
        from quality_policy import gate as quality_gate
        quality_gate(self,name)
        for filename in OUTPUTS[name]:
            path=self.safe_path(filename)
            if not path.is_file() or not path.stat().st_size: raise ValueError('Missing/empty output: '+filename)
        if name in ('design','requirements'):
            filename=OUTPUTS[name][0]; validate_schema(filename[:-5],load(self.safe_path(filename)))
        if name=='design':
            model=load(self.safe_path('design-model.json'));expected=self.snapshot()['input']['figma']
            if not model['screens'] or model['figma']['fileKey']!=expected['fileKey'] or parse_source(model['figma']['url'])['fileKey']!=expected['fileKey']:
                raise ValueError('Design scope does not match requested Figma file')
        if name=='requirements':
            from adlc import compile_models
            compile_models(load(self.safe_path('design-model.json')),load(self.safe_path('requirements.json')))
        if name=='srs':
            self.validate_bundle()
            model=load(self.safe_path('srs-model.json')); validate_schema('srs-model',model)
            from render_srs import render
            expected=render(load(self.safe_path('design-model.json')),load(self.safe_path('requirements.json')),model)
            if self.safe_path('SRS.md').read_text(encoding='utf-8')!=expected: raise ValueError('SRS document differs from validated model rendering')
            reqs={q['id'] for q in load(self.safe_path('requirements.json'))['requirements']}
            screens={s['id'] for s in load(self.safe_path('design-model.json'))['screens']}
            if {s['screenId'] for s in model['screens']}!=screens: raise ValueError('SRS screen coverage mismatch')
            if {r for s in model['screens'] for r in s['requirementIds']}!=reqs: raise ValueError('SRS requirement coverage mismatch')
            if any(q['source']['kind'] in ('unknown','assumed') for q in load(self.safe_path('requirements.json'))['requirements']): raise ValueError('Resolve assumed/unknown behavior before coding')
            questions=model['openQuestions']+load(self.safe_path('design-model.json'))['openQuestions']+load(self.safe_path('requirements.json'))['openQuestions']
            if questions: raise ValueError('Resolve behavior-changing design/requirement/SRS questions before implementation')
        if name=='jira':
            self.validate_bundle()
            receipts=load(self.safe_path('jira-receipts.json'))
            plan=load(self.safe_path('jira-plan.json'))
            if set(receipts) != {i['planId'] for i in plan['issues']}: raise ValueError('Jira receipt coverage mismatch')
            for receipt in receipts.values():
                self.confirmed_receipt('jira',receipt)
                if receipt.get('environment')!='live': raise ValueError('Fixture Jira results cannot pass live phase')
            if {r['key'] for r in receipts.values()} != set(plan['createdKeys']): raise ValueError('Jira key mismatch')
        if name in ('implementation','unit-tests','ui-tests'):
            manifest=load(self.safe_path(OUTPUTS[name][0]));validate_schema('work-manifest',manifest)
            if manifest['kind']!=name: raise ValueError('Wrong work manifest kind')
            known={q['id'] for q in load(self.safe_path('requirements.json'))['requirements']}
            if {q for x in manifest['entries'] for q in x['requirementIds']}!=known: raise ValueError('Work manifest requirement coverage mismatch')
            repo=Path(self.snapshot()['input']['repository'])
            for entry in manifest['entries']:
                if Path(entry['path']).is_absolute() or '..' in Path(entry['path']).parts: raise ValueError('Source path must be repository-relative')
                p=repo/entry['path']
                if not p.resolve().is_relative_to(repo) or not p.is_file() or digest(p)!=entry['sha256']:
                    raise ValueError('Invalid or stale source/test file: '+entry['path'])
        if name in ('unit-tests','ui-tests'):
            from runtime_contract import for_store
            for_store(self).validate_test_manifest(self.snapshot()['input']['repository'], manifest)
        if name=='xcode':
            from runtime_contract import for_store
            for_store(self).validate_build(self)
        if name=='review':
            for phase in ('implementation','unit-tests','ui-tests','xcode'): self.gate(phase)
            bundle=self.validate_bundle(complete=True)
            manifests={phase:load(self.safe_path(phase+'.json'))['entries'] for phase in ('implementation','unit-tests','ui-tests')}
            for link in bundle['traceability']['links']:
                q=link['requirementId']
                sources={e['path'] for e in manifests['implementation'] if q in e['requirementIds']}
                tests={tid for phase in ('unit-tests','ui-tests') for e in manifests[phase] if q in e['requirementIds'] for tid in e['testIds']}
                if set(link['sourceFiles'])!=sources or set(link['testIds'])!=tests: raise ValueError('Traceability does not match validated work manifests')
                for path in link['buildEvidence']:
                    evidence=Path(path) if Path(path).is_absolute() else self.safe_path(path)
                    if not evidence.exists(): raise ValueError('Traceability build evidence is missing')
            review=load(self.safe_path('review.json'));validate_schema('review',review)
            if review['criticalIssues'] or review['status']!='passed': raise ValueError('Review has unresolved critical issues')
        if name=='github':
            receipt=load(self.safe_path('github-receipt.json'));self.confirmed_receipt('github',receipt)
            if receipt.get('environment')!='live': raise ValueError('Fixture PR results cannot pass live phase')
    def validate_bundle(self,complete=False):
        return validate_bundle({n:load(self.safe_path(n+'.json')) for n in ('design-model','requirements','jira-plan','traceability')},complete)
    def finish(self,name,nonce,status,evidence,issues=()):
        if not isinstance(evidence,(list,tuple)) or any(not isinstance(v,str) or not v.strip() for v in evidence): raise ValueError('Evidence must contain nonempty strings')
        if not isinstance(issues,(list,tuple)) or any(not isinstance(v,str) or not v.strip() for v in issues): raise ValueError('Issues must contain nonempty strings')
        if status not in ('passed','failed','blocked','needs_approval'): raise ValueError('Invalid final phase status')
        if not evidence and status=='passed': raise ValueError('Passing phase needs evidence')
        with self.transaction():
            row=self.phase(name)
            if row['status']!='running' or row['nonce']!=nonce: raise ValueError('Stale or foreign phase writer')
            outputs=[]
            if status=='passed':
                for parent in DEPENDENCIES[name]: self.check_outputs(parent)
                self.gate(name)
                from quality_policy import policy
                extra=[]
                if policy(self):
                    if name=='jira':extra=['jira-test-receipts.json']
                    if name=='github':extra=['delivery-report.json']
                    if name=='review':extra=['architecture-audit.json','visual-report.json','jira-sync-report.json']
                    from project_qa import enabled as project_qa_enabled
                    if project_qa_enabled(self) and name in ('implementation','review'):
                        extra.append('behavior-review.json')
                for p in OUTPUTS[name]+extra:
                    snapshot='snapshots/'+name+'/'+nonce+'/'+p
                    atomic(self.safe_path(snapshot),self.safe_path(p).read_text(encoding='utf-8'))
                    outputs.append({'path':snapshot,'sha256':digest(self.safe_path(snapshot)),
                        'current':None if p in ('jira-plan.json','traceability.json') else p})
            self.db.execute('UPDATE phases SET status=?,outputs=?,evidence=?,issues=?,nonce=NULL WHERE name=?',
                (status,json.dumps(outputs),json.dumps(list(evidence)),json.dumps(list(issues)),name))
            self.event('phase-finish',{'phase':name,'status':status})
        return self.snapshot()
    def invalidate(self,name,reason):
        if not reason.strip(): raise ValueError('Invalidation requires a reason')
        affected={name};self.phase(name)
        while True:
            more={p for p,deps in DEPENDENCIES.items() if affected.intersection(deps)}-affected
            if not more: break
            affected.update(more)
        with self.transaction():
            for p in affected:
                self.db.execute("UPDATE phases SET status='pending',nonce=NULL,outputs='[]',evidence='[]',issues=? WHERE name=?",(json.dumps([reason]),p))
            self.event('invalidated',{'phases':sorted(affected),'reason':reason})
        return sorted(affected)
    def next(self):
        state=self.snapshot()['phases']
        for name in state:
            if state[name]['status']=='passed': self.check_outputs(name)
        ready=[name for name,deps in DEPENDENCIES.items() if state[name]['status']!='passed' and all(state[p]['status']=='passed' for p in deps)]
        from quality_policy import policy, require_approval
        if policy(self) and 'jira' in ready:
            try:require_approval(self)
            except (ValueError,OSError,KeyError,TypeError):
                preparation=[n for n in ready if n in ('codebase','architecture')]
                if preparation:ready=preparation
                else:return {'phase':'jira','status':'needs_approval','requiredOutputs':OUTPUTS['jira'],'action':'Prepare full documentation and obtain explicit approval'}
        # Do independent pending work before asking to resolve an unrelated blocker.
        for name in ready:
            if state[name]['status']=='pending':
                return {'phase':name,'status':'pending','requiredOutputs':OUTPUTS[name]}
        if ready:
            name=ready[0]
            return {'phase':name,'status':state[name]['status'],'requiredOutputs':OUTPUTS[name]}
        complete=all(v['status']=='passed' for v in state.values())
        if complete:
            from project_qa import enabled as project_qa_enabled
            if project_qa_enabled(self):
                self.gate('review');self.gate('github')
        return {'phase':None,'status':'complete' if complete else 'blocked'}
    def prepare_effect(self,service,target,source_id,payload):
        self.initialized()
        from quality_policy import policy, require_approval, stories
        if policy(self):
            require_approval(self)
            if service=='jira':stories(self)
        if service not in ('jira','github'): raise ValueError('Unsupported write service')
        if not re.fullmatch(r'[A-Za-z0-9_./-]+',target) or not source_id.strip(): raise ValueError('Invalid write scope')
        input_data=self.snapshot()['input']
        marker='adlc-'+hashlib.sha256((service+'|'+target+'|'+input_data['figma']['fileKey']+'|'+source_id).encode()).hexdigest()[:32]
        payload_hash=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        with self.transaction():
            row=self.db.execute('SELECT * FROM effects WHERE marker=?',(marker,)).fetchone()
            if row and row['payload_hash']!=payload_hash: raise ValueError('Payload changed for existing marker; reconcile/update explicitly')
            if not row:
                self.db.execute('INSERT INTO effects(marker,service,target,payload_hash,state) VALUES (?,?,?,?,?)',(marker,service,target,payload_hash,'needs_search'))
                self.event('effect-prepared',{'marker':marker,'service':service,'target':target})
        return self.effect(marker)
    def effect(self,marker):
        row=self.db.execute('SELECT * FROM effects WHERE marker=?',(marker,)).fetchone()
        if not row: raise ValueError('Unknown effect marker')
        d=dict(row)
        for key in ('receipt','search_receipt'): d[key]=json.loads(d[key]) if d[key] else None
        return d
    def search_result(self,marker,matches,receipt):
        # The host supplies normalized verified paginated connector results, not fabricated fixture matches.
        if not receipt.get('tool') or receipt.get('allPagesRead') is not True or not receipt.get('searchedAt'):
            raise ValueError('Complete live search receipt required')
        with self.transaction():
            effect=self.effect(marker)
            if effect['state']=='confirmed': return effect
            if len(matches)>1: raise ValueError('Ambiguous duplicate search; do not create')
            if effect['state'] in ('dispatched','uncertain') and not matches:
                raise ValueError('Uncertain write without a match must be resolved by provider; do not retry')
            if matches:
                self.validate_effect_receipt(effect,matches[0])
                self.db.execute("UPDATE effects SET state='confirmed',receipt=?,search_receipt=? WHERE marker=?",(json.dumps(matches[0]),json.dumps(receipt),marker))
            else:
                self.db.execute("UPDATE effects SET state='ready',search_receipt=? WHERE marker=?",(json.dumps(receipt),marker))
            self.event('effect-searched',{'marker':marker,'matches':len(matches)})
        return self.effect(marker)
    def dispatch(self,marker,authorization):
        from quality_policy import policy, require_approval
        if policy(self):require_approval(self)
        if not authorization.get('source') or not authorization.get('target') or not authorization.get('action'):
            raise ValueError('Host-verified scoped authorization required')
        with self.transaction():
            effect=self.effect(marker)
            if effect['state']!='ready': raise ValueError('Effect must have completed duplicate search before dispatch')
            if policy(self):
                from module_contract import authorize
                authorize(self,effect['service'],effect['target'],authorization['action'])
            if authorization['target']!=effect['target'] or authorization['action'] not in (effect['service']+'.create',effect['service']+'.update'): raise ValueError('Authorization scope mismatch')
            self.db.execute("UPDATE effects SET state='dispatched' WHERE marker=?",(marker,))
            self.event('effect-dispatched',{'marker':marker,'authorizationSource':authorization['source']})
        return self.effect(marker)
    def validate_effect_receipt(self,effect,receipt):
        if receipt.get('target')!=effect['target'] or receipt.get('marker')!=effect['marker'] or not receipt.get('tool'):
            raise ValueError('Receipt scope/marker/tool mismatch')
        if effect['service']=='jira':
            if not re.fullmatch(re.escape(effect['target'])+r'-[1-9][0-9]*',receipt.get('key','')): raise ValueError('Jira response key/project mismatch')
        elif not re.fullmatch(r'https://github.com/'+re.escape(effect['target'])+r'/pull/[1-9][0-9]*',receipt.get('url','')):
            raise ValueError('GitHub PR URL/repository mismatch')
    def confirm(self,marker,receipt):
        with self.transaction():
            effect=self.effect(marker);self.validate_effect_receipt(effect,receipt)
            if effect['state']=='confirmed':
                if effect['receipt']!=receipt: raise ValueError('Conflicting confirmed receipt')
                return effect
            if effect['state'] not in ('dispatched','uncertain'): raise ValueError('No write was dispatched')
            self.db.execute("UPDATE effects SET state='confirmed',receipt=? WHERE marker=?",(json.dumps(receipt),marker))
            self.event('effect-confirmed',{'marker':marker})
        return self.effect(marker)
    def uncertain(self,marker):
        with self.transaction():
            if self.effect(marker)['state']!='dispatched': raise ValueError('Only dispatched writes become uncertain')
            self.db.execute("UPDATE effects SET state='uncertain' WHERE marker=?",(marker,))
            self.event('effect-uncertain',{'marker':marker})
        return self.effect(marker)
    def confirmed_receipt(self,service,receipt):
        effect=self.effect(receipt.get('marker',''))
        if effect['service']!=service or effect['state']!='confirmed' or effect['receipt']!=receipt:
            raise ValueError('No confirmed journal receipt for this external action')
