"""Quality gates for new host-driven runs. Approval is supplied by the host from a user decision."""
import hashlib
import json
from pathlib import Path
from adlc import atomic
from validate_artifacts import load

DOCUMENTS=('visual-criteria.json','module-plan.json','integration-scope.json','screen-specifications.json','stack-decision.json','project-profile.json','SRS.md','srs-model.json','architecture.md','api-contracts.md','data-model.md','test-plan.json','environment-plan.json','cicd-plan.md','jira-story-details.json')

def policy(store):
    return store.db.execute("SELECT value FROM metadata WHERE key='qualityPolicy'").fetchone() is not None

def enable(store,version=2):
    if version not in (2,3):raise ValueError('Unsupported quality policy version')
    with store.transaction():
        store.initialized()
        store.db.execute("INSERT OR REPLACE INTO metadata VALUES ('qualityPolicy',?)",(str(version),))
        store.event('quality-policy-enabled',{'version':version,'existingHistoryPreserved':True})
    return {'qualityPolicy':version,'nextAction':'Prepare project-profile.json and complete approval package; do not approve on behalf of user'}

def document_names(store):
    from project_qa import enabled,DOCUMENTS as QA_DOCUMENTS
    return DOCUMENTS+QA_DOCUMENTS+('design-trace.json',) if enabled(store) else DOCUMENTS


def text(value,label):
    if not isinstance(value,str) or not value.strip():raise ValueError('Missing '+label)

def profile(store, required_setup=()):
    p=load(store.safe_path('project-profile.json'))
    for key in ('appType','mobileStrategy','frontendStack','backendStack','database','repository','jiraProject','deploymentTarget','architecture','decisionSource'):text(p.get(key),key)
    from runtime_contract import resolve
    resolve(p['mobileStrategy']).validate_profile(p)
    if any(not isinstance(p.get(k),list) or not p[k] or any(not isinstance(v,str) or not v.strip() for v in p[k]) or len(set(p[k]))!=len(p[k]) for k in ('languages','themeModes')):raise ValueError('Languages and theme modes require explicit project decisions')
    if not Path(p['repository']).is_absolute() or Path(p['repository']).resolve()!=Path(store.snapshot()['input']['repository']).resolve():raise ValueError('Profile repository differs from run')
    decision=load(store.safe_path('stack-decision.json'))
    for key in ('rationale','alternatives','userDecisionSource'):text(decision.get(key),key)
    if decision.get('selected')!={k:p[k] for k in ('frontendStack','backendStack','database','architecture')}:raise ValueError('Stack decision differs from project profile')
    setup=load(store.safe_path('setup-report.json'))
    needed={'interpreter','repository','design-input','jira','github','xcode'}
    if set(setup)!=needed:raise ValueError('Setup check coverage mismatch')
    for key,check in setup.items():
        if check.get('status') not in ('passed','blocked','pending'):raise ValueError('Invalid setup status: '+key)
        if key in required_setup and check['status']!='passed':raise ValueError('Setup check not verified: '+key)
        for field in ('checkedAt','tool','evidence'):text(check.get(field),key+' '+field)
    return p

def documentation_digest(store):
    profile(store)
    for n in document_names(store):
        if not store.safe_path(n).is_file() or not store.safe_path(n).stat().st_size:raise ValueError('Missing/empty document: '+n)
    from screen_contract import validate
    validate(store,load(store.safe_path('jira-story-details.json')))
    from module_contract import validate as validate_modules
    validate_modules(store)
    from fidelity_contract import validate_blueprint
    validate_blueprint(store)
    criteria=load(store.safe_path('visual-criteria.json'))
    expected={s['id']+'|'+t+'|'+l for s in load(store.safe_path('design-model.json'))['screens'] for t in profile(store)['themeModes'] for l in profile(store)['languages']}
    if not isinstance(criteria,dict) or set(criteria)!=expected:raise ValueError('Visual criteria coverage mismatch')
    for entry in criteria.values():
        if not isinstance(entry,dict) or set(entry)!={'channelTolerance','maxMismatchFraction'}:raise ValueError('Invalid visual criteria')
        tolerance=entry['channelTolerance'];fraction=entry['maxMismatchFraction']
        if type(tolerance)!=int or not 0<=tolerance<=32 or type(fraction) not in (int,float) or not 0<=fraction<=0.05:raise ValueError('Invalid visual tolerance')
    from project_qa import enabled,plan
    if enabled(store):
        plan(store)
        from interaction_contract import validate_store
        validate_store(store)
        from design_trace import validate as validate_design_trace
        validate_design_trace(store)
    hashes=document_hashes(store)
    verify_document_review(store,hashes)
    return hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()


def document_hashes(store):
    hashes={}
    for name in document_names(store):
        path=store.safe_path(name)
        if not path.is_file() or not path.stat().st_size:raise ValueError('Missing/empty document: '+name)
        content=path.read_text(encoding='utf-8')
        if path.suffix=='.json':content=json.dumps(json.loads(content),sort_keys=True,separators=(',',':'),ensure_ascii=False)
        else:content='\n'.join(line.rstrip() for line in content.replace('\r\n','\n').strip().splitlines())
        hashes[name]=hashlib.sha256(content.encode()).hexdigest()
    return hashes


def verify_document_review(store,hashes):
    path=store.safe_path('document-review.json')
    if not path.is_file():raise ValueError('Independent document review required before approval')
    review=load(path)
    for key in ('producer','reviewer','reviewedAt'):text(review.get(key),key)
    if review['producer']==review['reviewer']:raise ValueError('Document reviewer must differ from producer')
    if review.get('documentHashes')!=hashes:raise ValueError('Document review is stale; re-review changed artifacts')
    if review.get('status')!='passed' or review.get('blockers')!=[]:raise ValueError('Document review has unresolved defects')
    required={'design-grounding','component-detail','test-quality','flow-honesty','usability'}
    checks=review.get('criteria',{})
    if not isinstance(checks,dict) or set(checks)!=required:raise ValueError('Document review rubric is incomplete')
    for name,check in checks.items():
        if not isinstance(check,dict) or check.get('status')!='passed':raise ValueError('Document review failed: '+name)
        text(check.get('evidence'),name+' evidence')
    return review

def approval_status(store):
    row=store.db.execute("SELECT value FROM metadata WHERE key='documentationApproval'").fetchone()
    if not row:return {'status':'needs_approval','checkpoint':'module-plan','reason':'No user-approved module/document package'}
    decision=json.loads(row[0])
    try:
        current=documentation_digest(store)
        changed=[n for n,h in document_hashes(store).items() if decision.get('documentHashes',{}).get(n)!=h]
        return {'status':'approved' if decision.get('documentDigest')==current else 'needs_approval','checkpoint':'module-plan','changedDocuments':changed}
    except (ValueError,OSError,KeyError,TypeError) as error:return {'status':'blocked','checkpoint':'module-plan','reason':str(error)}

def approve(store,decision):
    if not policy(store):raise ValueError('Enable quality policy first')
    for key in ('approvedBy','decisionSource','approvedAt'):text(decision.get(key),key)
    current=documentation_digest(store)
    if decision.get('documentDigest')!=current or decision.get('approved') is not True:raise ValueError('User approval must identify the current document digest')
    decision={**decision,'documentHashes':document_hashes(store),'checkpoint':'module-plan'}
    with store.transaction():
        store.db.execute("INSERT OR REPLACE INTO metadata VALUES ('documentationApproval',?)",(json.dumps(decision),))
        store.event('documentation-approved',decision)
    return {'approvedDigest':current}

def require_approval(store):
    row=store.db.execute("SELECT value FROM metadata WHERE key='documentationApproval'").fetchone()
    if not row or json.loads(row[0])['documentDigest']!=documentation_digest(store):raise ValueError('Explicit user approval of current documentation required; changes invalidate approval')

def stories(store,live=False,draft=False):
    plan=load(store.safe_path('jira-plan.json'))
    details=load(store.safe_path('jira-story-details.json'))
    if set(details)!={i['planId'] for i in plan['issues']}:raise ValueError('Story detail coverage mismatch')
    refs=load(store.safe_path('jira-receipts.json')) if live else {}
    from screen_contract import validate
    validate(store,details,allow_unresolved=draft)
    test_receipts=load(store.safe_path('jira-test-receipts.json')) if live else {}
    seen=set();case_ids=set()
    for issue in plan['issues']:
        if live:
            from screen_contract import render_story
            expected=hashlib.sha256(render_story(details[issue['planId']],load(store.safe_path('screen-specifications.json'))).encode()).hexdigest()
            if refs[issue['planId']].get('descriptionSha256')!=expected:raise ValueError('Jira story content verification missing/stale')
        d=details[issue['planId']]
        if set(d.get('requirementIds',[]))!=set(issue.get('sourceRequirements',[])):raise ValueError('Story detail requirements differ from plan')
        for k in ('description','branchName','scope','outOfScope','implementationNotes'):text(d.get(k),k)
        if d['branchName'] in seen or not d['branchName'].startswith('feature/'):raise ValueError('Story branch names must be unique feature branches')
        seen.add(d['branchName'])
        if not d.get('acceptanceCriteria') or not isinstance(d.get('dependencies'),list):raise ValueError('Invalid story criteria/dependencies')
        for kind in ('unit','ui'):
            tasks=d.get('testSubtasks',{}).get(kind,[])
            if not tasks:raise ValueError('Every story/task needs unit and UI test subtask cases or explicit approved not-applicable case')
            for t in tasks:
                for k in ('caseId','title','preconditions','steps','expectedResult'):text(t.get(k),k)
                if t['caseId'] in case_ids:raise ValueError('Duplicate test case ID')
                case_ids.add(t['caseId'])
                if live:
                    receipt=test_receipts.get(t['caseId'],{});store.confirmed_receipt('jira',receipt)
                    from screen_contract import render_case
                    if receipt.get('descriptionSha256')!=hashlib.sha256(render_case(t).encode()).hexdigest():raise ValueError('Jira test content verification missing/stale')
                    if receipt.get('environment')!='live' or receipt.get('parentKey')!=refs[issue['planId']]['key']:raise ValueError('Test subtask receipt must verify live story parent')

def evidence_file(store,entry,base=None):
    path=Path(entry['path'])
    if path.is_absolute() or '..' in path.parts:raise ValueError('Evidence path must be relative')
    root=Path(base or store.root).resolve();p=(root/path).resolve()
    if not p.is_relative_to(root) or not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:raise ValueError('Missing/stale quality evidence: '+str(path))
    return p

def review(store):
    repo=store.snapshot()['input']['repository'];p=profile(store)
    report=load(store.safe_path('architecture-audit.json'))
    required={'mvvm','screen-isolation','dependency-injection','shared-components','utilities','fonts','colors','localized-strings','theme-modes','environment-config','secret-exclusion','cicd'}
    if set(report)!=required:raise ValueError('Architecture audit coverage mismatch')
    for name,entry in report.items():
        text(entry.get('rationale'),name)
        if entry.get('status')!='passed' or not entry.get('files'):raise ValueError('Architecture check failed: '+name)
        for e in entry['files']:evidence_file(store,e,repo)
    from fidelity_contract import visual_acceptance
    visual_acceptance(store)
    sync=load(store.safe_path('jira-sync-report.json'))
    requirements={q['id'] for q in load(store.safe_path('requirements.json'))['requirements']}
    if set(sync)!=requirements:raise ValueError('Jira synchronization requirement coverage mismatch')
    manifests={n:load(store.safe_path(n+'.json'))['entries'] for n in ('implementation','unit-tests','ui-tests')}
    for q,e in sync.items():
        sources={i['path'] for i in manifests['implementation'] if q in i['requirementIds']}
        tests={t for n in ('unit-tests','ui-tests') for i in manifests[n] if q in i['requirementIds'] for t in i['testIds']}
        if set(e.get('sourceFiles',[]))!=sources or set(e.get('testIds',[]))!=tests:raise ValueError('Jira sync differs from code/test manifests')
        evidence_file(store,e['testReport']);text(e.get('commit'), 'sync commit');text(e.get('branch'),'sync branch')
        store.confirmed_receipt('jira',e['receipt'])
        if e['receipt'].get('environment')!='live' or e['receipt'].get('operation')!='update':raise ValueError('Live Jira update receipt required')

def before_begin(store,name):
    if not policy(store):return
    needed={'interpreter','repository'}
    if name=='design':needed.add('design-input')
    if name=='jira':needed.add('jira')
    if name=='xcode':needed.add('xcode')
    if name=='github':needed.add('github')
    profile(store,needed)
    if name in ('jira','implementation','unit-tests','ui-tests','xcode','review','github'):require_approval(store)
    if name=='jira':stories(store)
    if name=='implementation':
        if store.phase('jira')['status']!='passed':raise ValueError('Approved Jira stories/test subtasks must precede coding')
        store.check_outputs('jira')

def gate(store,name):
    if not policy(store):return
    needed={'interpreter','repository'}
    if name=='design':needed.add('design-input')
    if name=='jira':needed.add('jira')
    if name=='xcode':needed.add('xcode')
    if name=='github':needed.add('github')
    profile(store,needed)
    if name in ('jira','implementation','unit-tests','ui-tests','xcode','review','github'):require_approval(store)
    from project_qa import enabled,runtime,execution
    if enabled(store):
        if name=='implementation':
            from story_lifecycle import all_delivered
            all_delivered(store)
            from design_trace import validate as validate_design_trace
            validate_design_trace(store)
            from behavior_audit import validate as validate_behavior
            validate_behavior(store)
            from screen_work_contract import validate_current
            validate_current(store)
            runtime(store)
        if name in ('unit-tests','ui-tests'):
            execution(store,'unit' if name=='unit-tests' else 'ui')
            from test_quality_review import validate as validate_test_review
            validate_test_review(store,name)
        if name=='review':
            from story_lifecycle import all_delivered
            all_delivered(store)
            from design_trace import validate as validate_design_trace
            validate_design_trace(store)
            runtime(store);execution(store,'unit');execution(store,'ui')
            from behavior_audit import validate as validate_behavior
            validate_behavior(store,executed=True)
            from test_quality_review import validate as validate_test_review
            validate_test_review(store,'unit-tests');validate_test_review(store,'ui-tests')
    if name=='implementation':
        if store.phase('jira')['status']!='passed':raise ValueError('Jira must pass before implementation')
        from fidelity_contract import visual_acceptance
        visual_acceptance(store)
    if name=='jira':stories(store,True)
    if name=='review':review(store)
    if name=='github':
        delivery=load(store.safe_path('delivery-report.json'))
        receipt=load(store.safe_path('github-receipt.json'))
        if delivery.get('prUrl')!=receipt.get('url'):raise ValueError('Delivery PR URL mismatch')
        for key in ('repository','branch','headCommit','baseBranch','verifiedAt','tool'):text(delivery.get(key),key)
        if delivery['repository']!=receipt.get('target'):raise ValueError('Delivery repository differs from confirmed PR')
        if not delivery.get('ciChecks') or any(c.get('status')!='passed' or c.get('headCommit')!=delivery['headCommit'] or not c.get('url') for c in delivery['ciChecks']):raise ValueError('Passing CI receipts for current PR head required')
        if not isinstance(delivery.get('releaseBlockers'),list):raise ValueError('Explicit release blockers required')
