"""Bind an independent semantic test review to current source and planned cases."""
import hashlib,json
from pathlib import Path
from validate_artifacts import load
from quality_policy import evidence_file

CRITERIA=('subject','scenario-setup','action','observable-oracle','negative-control','screen-requirement-linkage')

def validate(store,kind,case_ids=None):
    manifest=load(store.safe_path(kind+'.json'))
    review=load(store.safe_path(kind+'-quality-review.json'))
    for field in ('producer','reviewer','reviewedAt'):
        if not isinstance(review.get(field),str) or not review[field].strip():raise ValueError('Missing test reviewer '+field)
    if review['producer']==review['reviewer']:raise ValueError('Test reviewer must differ from producer')
    if review.get('status')!='passed' or review.get('blockers')!=[]:raise ValueError('Test quality review has unresolved defects')
    names=(kind+'.json','jira-story-details.json','edge-case-matrix.json','implementation.json')
    expected={n:hashlib.sha256(store.safe_path(n).read_bytes()).hexdigest() for n in names}
    if review.get('inputHashes')!=expected:raise ValueError('Stale test quality review inputs')
    source={e['path']:e['sha256'] for e in manifest['entries']}
    if review.get('testSourceHashes')!=source:raise ValueError('Test review source coverage differs')
    repo=store.snapshot()['input']['repository']
    for path,digest in source.items():evidence_file(store,{'path':path,'sha256':digest},repo)
    from test_source_quality import methods,body_signature,mask_comments_and_strings,validate_manifest
    validate_manifest(repo,manifest)
    bodies={}
    for path in source:
        for name,body in methods((Path(repo)/path).read_text()).items():
            bodies.setdefault(name,[]).append((path,body))
    details=load(store.safe_path('jira-story-details.json'))
    test_kind='unit' if kind=='unit-tests' else 'ui'
    planned={c['caseId']:c for detail in details.values() for c in detail['testSubtasks'][test_kind]}
    if case_ids is not None:
        if not case_ids or not set(case_ids).issubset(planned) or not set(case_ids).issubset(review.get('cases',{})):raise ValueError('Story semantic test review case coverage differs')
        planned={cid:planned[cid] for cid in case_ids}
    elif set(review.get('cases',{}))!=set(planned):raise ValueError('Semantic test review case coverage differs')
    test_ids={t.removesuffix('()') for e in manifest['entries'] for t in e['testIds']}
    implementation=load(store.safe_path('implementation.json'))
    impl={e['path']:e['sha256'] for e in implementation['entries']}
    for cid,case in planned.items():
        entry=review['cases'][cid];tid=entry.get('testId','').removesuffix('()')
        if tid not in test_ids or tid.split('/')[-1]!=case['automationName'].removesuffix('()'):raise ValueError('Test review automation differs from planned scenario')
        method=tid.split('/')[-1];matches=bodies.get(method,[])
        if len(matches)!=1:raise ValueError('Unambiguous reviewed test body required: '+cid)
        path,body=matches[0];binding=entry.get('codeBindings',{})
        if binding.get('path')!=path or binding.get('bodySha256')!=body_signature(body):
            raise ValueError('Semantic review must bind the exact test body: '+cid)
        oracle=binding.get('oracleSnippet','')
        clean=lambda value: ''.join(mask_comments_and_strings(value).split())
        syntax=lambda value: ''.join(mask_comments_and_strings(value,True).split())
        if not oracle.strip().startswith('XCTAssert') or clean(oracle) not in clean(body) or syntax(oracle) not in syntax(body):
            raise ValueError('Reviewed oracle must be actual XCTest source: '+cid)
        action=binding.get('actionSnippet','')
        behavioral=bool(case.get('interactionAssertions')) or bool(set(case.get('categories',[]))-{'render','presence','accessibility','responsive','locale-theme'})
        if behavioral and (not action.strip() or clean(action) not in clean(body) or syntax(action) not in syntax(body) or '.launch(' in clean(action)):
            raise ValueError('Behavior case requires a concrete scenario action in source: '+cid)
        subject=entry.get('subjectEvidence',{})
        if impl.get(subject.get('path'))!=subject.get('sha256'):raise ValueError('Test subject must be current production implementation')
        evidence_file(store,subject,repo)
        checks=entry.get('criteria',{})
        if set(checks)!=set(CRITERIA):raise ValueError('Test semantic rubric incomplete')
        for key,value in checks.items():
            if value.get('status')!='passed' or not isinstance(value.get('evidence'),str) or not value['evidence'].strip():raise ValueError('Test semantic criterion failed: '+key)
    return True
