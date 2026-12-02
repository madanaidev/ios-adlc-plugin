"""Sequential story leases: branch -> scoped native/V-model gates -> commit/confirmed PR/CI."""
import hashlib
import json
import subprocess
from pathlib import Path
from validate_artifacts import load
from fidelity_contract import file_hash


def git(repo,*args):
    result=subprocess.run(['git',*args],cwd=repo,capture_output=True,text=True,timeout=30)
    if result.returncode:raise ValueError('Git verification failed: '+result.stderr.strip())
    return result.stdout.strip()


def setup(store):
    store.db.execute('CREATE TABLE IF NOT EXISTS story_work (id TEXT PRIMARY KEY, status TEXT NOT NULL, data TEXT NOT NULL)')


def status(store):
    setup(store)
    return {r['id']:dict(json.loads(r['data']),status=r['status']) for r in store.db.execute('SELECT * FROM story_work')}


def story(store,sid):
    details=load(store.safe_path('jira-story-details.json'))
    if sid not in details:raise ValueError('Unknown approved story')
    return details[sid]


def begin(store,sid):
    from quality_policy import require_approval
    require_approval(store)
    if store.phase('implementation')['status']!='running':raise ValueError('Begin the root implementation attempt before a story lease')
    if store.phase('jira')['status']!='passed':raise ValueError('Confirmed Jira story/subtasks required before story work')
    store.check_outputs('jira')
    item=story(store,sid);repo=store.snapshot()['input']['repository']
    if git(repo,'branch','--show-current')!=item['branchName']:raise ValueError('Check out the approved story branch before beginning')
    if git(repo,'status','--porcelain'):raise ValueError('Story branch must start clean; preserve/commit existing work first')
    baseline=git(repo,'rev-parse','HEAD')
    with store.transaction():
        rows=status(store)
        if any(v['status']!='delivered' for v in rows.values()):raise ValueError('Finish/deliver the active story before picking another')
        if sid in rows:raise ValueError('Story already has a delivery history; do not duplicate it')
        if any(v['branch']==item['branchName'] for v in rows.values()):raise ValueError('Stories require separate approved branches')
        for dep in item.get('dependencyStoryIds',[]):
            if dep not in rows or rows[dep]['status']!='delivered':raise ValueError('Story dependency not delivered')
            git(repo,'merge-base','--is-ancestor',rows[dep]['headCommit'],'HEAD')
        data={'branch':item['branchName'],'baselineCommit':baseline,'storySha256':hashlib.sha256(json.dumps(item,sort_keys=True).encode()).hexdigest()}
        store.db.execute('INSERT INTO story_work VALUES (?,?,?)',(sid,'active',json.dumps(data)))
        store.event('story-begin',{'storyId':sid,**data})
    return status(store)[sid]


def current(store,sid,expected):
    from quality_policy import require_approval
    require_approval(store)
    rows=status(store)
    if sid not in rows or rows[sid]['status']!=expected:raise ValueError('Story is not '+expected)
    row=rows[sid];item=story(store,sid)
    if hashlib.sha256(json.dumps(item,sort_keys=True).encode()).hexdigest()!=row['storySha256']:raise ValueError('Story definition changed; repair/review explicitly')
    if git(store.snapshot()['input']['repository'],'branch','--show-current')!=row['branch']:raise ValueError('Wrong active story branch')
    return row,item


def remote_pr(url,head,branch,connector=None):
    # Read-only provider verification. Unavailable auth/tool/network blocks delivery.
    if connector is not None:
        if connector.environment!='live' or not connector.read_tool:raise ValueError('Authenticated live GitHub read-back connector required')
        data=connector.read_pr(url)
    else:
        try:result=subprocess.run(['gh','pr','view',url,'--json','url,headRefOid,headRefName,statusCheckRollup'],capture_output=True,text=True,timeout=60)
        except OSError as error:raise ValueError('GitHub read-back needs an authenticated host connector adapter or installed gh') from error
        if result.returncode:raise ValueError('Cannot verify actual story PR head/CI through authenticated gh')
        data=json.loads(result.stdout)
    if data.get('url')!=url or data.get('headRefOid')!=head or data.get('headRefName')!=branch:raise ValueError('Actual PR head differs from verified story commit')
    checks=data.get('statusCheckRollup',[])
    if not checks or any((c.get('conclusion') or c.get('state'))!='SUCCESS' for c in checks):raise ValueError('Actual PR CI is missing, pending, skipped or failed')
    return data


def verify(store,sid):
    from test_source_quality import validate_manifest
    from native_receipt import validate as native
    from fidelity_contract import visual_acceptance
    from behavior_audit import validate as behavior
    from design_trace import validate as trace
    row,item=current(store,sid,'active');repo=Path(store.snapshot()['input']['repository'])
    manifests={n:load(store.safe_path(n+'.json')) for n in ('implementation','unit-tests','ui-tests')}
    for manifest in manifests.values():
        for e in manifest['entries']:
            p=(repo/e['path']).resolve()
            if not p.is_relative_to(repo.resolve()) or not p.is_file() or file_hash(p)!=e['sha256']:raise ValueError('Story source/test manifest stale')
    for kind in ('unit','ui'):
        manifest=manifests[kind+'-tests'];validate_manifest(repo,manifest)
        expected={c['automationName'].removesuffix('()') for c in item['testSubtasks'][kind]}
        supplied={t.split('/')[-1].removesuffix('()') for e in manifest['entries'] for t in e['testIds']}
        if not expected or not expected.issubset(supplied):raise ValueError('Story planned native cases missing')
    receipt=load(store.safe_path('xcode-receipt.json'))
    source_digest=hashlib.sha256(''.join(file_hash(store.safe_path(n+'.json')) for n in manifests).encode()).hexdigest()
    if receipt.get('sourceDigest')!=source_digest:raise ValueError('Story build is stale')
    native(receipt,{t for n in ('unit-tests','ui-tests') for e in manifests[n]['entries'] for t in e['testIds']})
    trace(store);visual_acceptance(store,item['screenIds']);behavior(store,executed=True,screen_ids=item['screenIds'])
    from test_quality_review import validate as test_review
    # Current planned cases in the review may include future work only if their source/evidence exists.
    from project_qa import execution
    for kind in ('unit','ui'):
        ids={c['caseId'] for c in item['testSubtasks'][kind]}
        execution(store,kind,ids);test_review(store,kind+'-tests',ids)
    files={e['path']:e['sha256'] for m in manifests.values() for e in m['entries']}
    evidence={n:file_hash(store.safe_path(n)) for n in ('implementation.json','unit-tests.json','ui-tests.json','xcode-receipt.json','visual-report.json','render-audit.json','behavior-review.json','qa-test-results.json','unit-tests-quality-review.json','ui-tests-quality-review.json','design-trace.json')}
    snapshots={}
    from adlc import atomic
    for name,digest in evidence.items():
        relative='snapshots/stories/'+hashlib.sha256(sid.encode()).hexdigest()+'/'+source_digest+'/'+name
        atomic(store.safe_path(relative),store.safe_path(name).read_text())
        snapshots[name]={'path':relative,'sha256':digest}
    data={k:v for k,v in row.items() if k!='status'};data.update(files=files,evidenceHashes=evidence,evidenceSnapshots=snapshots)
    with store.transaction():
        current(store,sid,'active')
        store.db.execute('UPDATE story_work SET status=?,data=? WHERE id=?',('verified',json.dumps(data),sid))
        store.event('story-verified',{'storyId':sid,'evidenceHashes':evidence})
    return status(store)[sid]


def deliver(store,sid,delivery,connector=None):
    row,item=current(store,sid,'verified');repo=store.snapshot()['input']['repository']
    head=git(repo,'rev-parse','HEAD')
    if head==row['baselineCommit'] or git(repo,'status','--porcelain'):raise ValueError('A clean verified story commit is required')
    for name,digest in row['evidenceHashes'].items():
        if file_hash(store.safe_path(name))!=digest:raise ValueError('Story evidence changed after verification; reverify')
    changed=False
    for path,digest in row['files'].items():
        data=subprocess.run(['git','show',head+':'+path],cwd=repo,capture_output=True,timeout=30)
        if data.returncode or hashlib.sha256(data.stdout).hexdigest()!=digest:raise ValueError('Committed story source differs from verified files')
        baseline=subprocess.run(['git','show',row['baselineCommit']+':'+path],cwd=repo,capture_output=True,timeout=30)
        if baseline.returncode or hashlib.sha256(baseline.stdout).hexdigest()!=digest:changed=True
    if not changed:raise ValueError('Story commit changes no verified source/test file from its baseline')
    if delivery.get('headCommit')!=head or delivery.get('branch')!=row['branch']:raise ValueError('Story delivery head/branch mismatch')
    receipt=delivery.get('prReceipt',{})
    store.confirmed_receipt('github',receipt)
    if receipt.get('environment')!='live' or not receipt.get('url') or delivery.get('prUrl')!=receipt['url']:raise ValueError('Confirmed live story PR required')
    checks=delivery.get('ciChecks',[])
    if not checks or any(c.get('status')!='passed' or c.get('headCommit')!=head or not c.get('url') for c in checks):raise ValueError('Passing CI for story commit required')
    observed=remote_pr(receipt['url'],head,row['branch'],connector)
    data={k:v for k,v in row.items() if k!='status'};data.update(headCommit=head,prUrl=receipt['url'],delivery=delivery,providerReadback=observed)
    with store.transaction():
        current(store,sid,'verified')
        store.db.execute('UPDATE story_work SET status=?,data=? WHERE id=?',('delivered',json.dumps(data),sid))
        store.event('story-delivered',{'storyId':sid,'headCommit':head,'prUrl':receipt['url']})
    return status(store)[sid]


def all_delivered(store):
    rows=status(store);stories=load(store.safe_path('jira-story-details.json'))
    if set(rows)!=set(stories) or any(v['status']!='delivered' for v in rows.values()):raise ValueError('Every Jira story requires separate verified commit/PR/CI before project completion')
    for item in rows.values():
        if not item.get('evidenceSnapshots'):raise ValueError('Missing immutable story verification history')
        for entry in item['evidenceSnapshots'].values():
            if file_hash(store.safe_path(entry['path']))!=entry['sha256']:raise ValueError('Story verification snapshot changed')
    return rows


def repair(store,sid,reason):
    if not isinstance(reason,str) or not reason.strip():raise ValueError('Repair reason required')
    row,_=current(store,sid,'verified')
    with store.transaction():
        store.event('story-repair',{'storyId':sid,'reason':reason,'previousVerification':row})
        store.db.execute('UPDATE story_work SET status=? WHERE id=?',('active',sid))
    return status(store)[sid]
