"""Content-addressed per-criterion/screen verification obligations, not execution."""
import copy
import hashlib
import json
from pathlib import Path
from adlc import atomic
from flutter_adapter import sha
from flutter_design_readiness import inspect
from interaction_contract import FEATURES, ROLES
from validate_artifacts import validate_schema

LAYERS = ('unit','ui','native','visual')
MINIMUM = {'layout':{'ui','native','visual'}, 'navigation':{'unit','ui','native'},
    'interaction':{'unit','ui','native'}, 'business-rule':{'unit','ui','native'},
    'integration':{'unit','ui','native'}, 'accessibility':{'ui','native'}, 'other':set(LAYERS)}
PREFIX = {'unit':'UT','ui':'UIT','native':'NAT','visual':'VIS'}


def _id(rid, sid, criterion):
    encoded=json.dumps([rid,sid,criterion],ensure_ascii=True,separators=(',',':')).encode()
    return 'OBL-'+hashlib.sha256(encoded).hexdigest()[:24].upper()


def _context(import_root, requirements_file, srs_file):
    report=inspect(import_root)
    req=json.loads(Path(requirements_file).read_text());validate_schema('requirements',req)
    srs=json.loads(Path(srs_file).read_text());validate_schema('srs-model',srs)
    requirements={r['id']:r for r in req['requirements']}
    if not requirements or len(requirements)!=len(req['requirements']):raise ValueError('Unique nonempty requirement IDs required')
    screens={s['screenId']:s for s in report['screens']}
    srs_screens={s['screenId']:s for s in srs['screens']}
    if len(srs_screens)!=len(srs['screens']) or set(srs_screens)!=set(screens):raise ValueError('SRS must cover all imported screens exactly once')
    expected={};trees={}
    for sid,screen in screens.items():
        nodes={}
        def walk(node):
            if node['id'] in nodes:raise ValueError('Ambiguous obligation source node')
            nodes[node['id']]=node
            for child in node.get('children',[]):walk(child)
        walk(json.loads((Path(import_root)/'evidence'/screen['source']['path']).read_text())['tree']);trees[sid]=nodes
    for rid,r in sorted(requirements.items()):
        if rid.startswith('BR-') != (r['type']=='business_rule'):raise ValueError('Requirement ID/type mismatch')
        if not r.get('screens') or not set(r['screens']).issubset(screens):raise ValueError('Explicit imported requirement screens required')
        for sid in sorted(r['screens']):
            if rid not in srs_screens[sid]['requirementIds']:raise ValueError('Requirement is missing from its SRS screen')
            for criterion in sorted(r['acceptanceCriteria']):
                oid=_id(rid,sid,criterion)
                if oid in expected:raise ValueError('Ambiguous duplicate obligation identity')
                screen=screens[sid]
                expected[oid]={'requirementId':rid,'screenId':sid,'criterion':criterion,
                    'sourceBinding':{'figmaNodeId':screen['figmaNodeId'],'sourceSha256':screen['source']['sha256'],
                                     'referenceSha256':screen['reference']['sha256']}}
    for sid,s in srs_screens.items():
        if any(rid not in requirements or sid not in requirements[rid]['screens'] for rid in s['requirementIds']):
            raise ValueError('SRS requirement/screen relationship differs')
    return report,req,srs,requirements,screens,trees,expected


def draft(import_root, requirements_file, srs_file):
    report,req,srs,requirements,screens,trees,expected=_context(import_root,requirements_file,srs_file)
    obligations={};cases={}
    for oid,identity in expected.items():
        sid=identity['screenId'];source=requirements[identity['requirementId']]['source']
        candidates=[source['figmaNodeId']] if source.get('figmaNodeId') in trees[sid] else []
        obligation={**identity,'category':None,'interactionFamily':None,'classificationReason':None,
            'effectScope':None,'sourceNodeIds':[],'sourceNodeCandidates':candidates,'crossScreenRationale':None,'layers':{}}
        for kind in LAYERS:
            cid=PREFIX[kind]+'-'+oid[4:]
            obligation['layers'][kind]={'applicable':None,'reason':None,'caseIds':[cid]}
            cases[cid]={'obligationId':oid,'kind':kind,'screenId':sid,'requirementCriterion':identity['criterion'],
                'preconditions':None,'testData':None,'stepsDetailed':[],'expectedResults':[],
                'automationTarget':None,'boundaryOrFailurePlan':None}
        obligations[oid]=obligation
    proposed=copy.deepcopy(srs)
    for screen in proposed['screens']:
        for kind in ('unit','ui'):
            screen[kind+'TestCases']=sorted(cid for cid,c in cases.items() if c['screenId']==screen['screenId'] and c['kind']==kind)
    proposed['openQuestions']=list(dict.fromkeys(proposed['openQuestions']+[
        'Current-runtime obligation classification, source bindings, test applicability and observable oracles require review; generated cases are not implemented tests.']))
    return {'schemaVersion':'1.0','runtime':'flutter','sourceArchiveSha256':report['sourceArchiveSha256'],
        'importModelSha256':report['importModelSha256'],'requirementsSha256':sha(requirements_file),'historicalSrsSha256':sha(srs_file),
        'obligations':obligations,'cases':cases,'proposedSrsModel':proposed}


def _text(value):return isinstance(value,str) and bool(value.strip())


def audit(import_root, requirements_file, srs_file, plan_file):
    report,req,srs,requirements,screens,trees,expected=_context(import_root,requirements_file,srs_file)
    plan=json.loads(Path(plan_file).read_text());validate_schema('flutter-verification-obligations',plan)
    if (plan['sourceArchiveSha256']!=report['sourceArchiveSha256'] or plan['importModelSha256']!=report['importModelSha256']
        or plan['requirementsSha256']!=sha(requirements_file) or plan['historicalSrsSha256']!=sha(srs_file)):
        raise ValueError('Stale obligation input/source hashes')
    if set(plan['obligations'])!=set(expected):raise ValueError('Every criterion on every declared screen requires exactly one stable obligation')
    proposed=plan['proposedSrsModel'];validate_schema('srs-model',proposed)
    proposed_screens={s['screenId']:s for s in proposed['screens']}
    if len(proposed_screens)!=len(proposed['screens']) or set(proposed_screens)!=set(screens):raise ValueError('Proposed SRS screen coverage differs')
    all_nodes=set().union(*(set(nodes) for nodes in trees.values()))
    gaps=[];used=set();targets={k:set() for k in LAYERS};covered={sid:set() for sid in screens}
    mapped_srs={sid:{'unit':set(),'ui':set()} for sid in screens};families={sid:{} for sid in screens}
    for oid,identity in expected.items():
        item=plan['obligations'][oid];sid=identity['screenId'];rid=identity['requirementId'];source=requirements[rid]['source']
        if any(item[k]!=v for k,v in identity.items()):raise ValueError('Obligation criterion/screen/source identity changed')
        if not set(item['sourceNodeIds']).issubset(trees[sid]) or not set(item['sourceNodeCandidates']).issubset(trees[sid]):
            raise ValueError('Unknown obligation source node')
        if not item['sourceNodeIds']:gaps.append({'obligationId':oid,'reason':'Explicit criterion source-node bindings missing'})
        covered[sid].update(item['sourceNodeIds'])
        if (source.get('figmaNodeId') and source['figmaNodeId'] not in all_nodes) or (source['kind']=='observed' and source.get('figmaNodeId') not in all_nodes):
            gaps.append({'obligationId':oid,'reason':'Claimed observed source must exist in imported evidence'})
        if source['kind'] in ('unknown','assumed'):gaps.append({'obligationId':oid,'reason':'Unresolved requirement source'})
        if source.get('figmaNodeId') not in trees[sid] and not _text(item['crossScreenRationale']):
            gaps.append({'obligationId':oid,'reason':'Per-screen application of absent/cross-screen source citation requires rationale'})
        category=item['category'];family=item['interactionFamily']
        if category is None or not _text(item['classificationReason']):gaps.append({'obligationId':oid,'reason':'Verification category and rationale unresolved'})
        if category=='other':gaps.append({'obligationId':oid,'reason':'Unsupported verification category requires a reviewed adapter'})
        if category=='interaction':
            if family is None:gaps.append({'obligationId':oid,'reason':'Interaction family unresolved'})
            else:
                for node in item['sourceNodeIds']:families[sid].setdefault(node,set()).add(family)
        elif family is not None:raise ValueError('Interaction family only belongs to interaction obligations')
        scope=item['effectScope']
        if scope is None:gaps.append({'obligationId':oid,'reason':'Effect scope unresolved'})
        elif scope in ('durable-local','remote','native-permission'):
            gaps.append({'obligationId':oid,'reason':'Declared native/provider/persistence effects need separate execution qualification','scope':scope})
        if scope=='not-applicable' and category not in ('layout','accessibility'):
            gaps.append({'obligationId':oid,'reason':'Functional behavior cannot waive its effect scope as not-applicable'})
        for kind,layer in item['layers'].items():
            applicable=layer['applicable'];refs=layer['caseIds']
            if applicable is None or not _text(layer['reason']):gaps.append({'obligationId':oid,'kind':kind,'reason':'Explicit test-layer applicability/rationale missing'})
            if category in MINIMUM and kind in MINIMUM[category] and applicable is False:
                gaps.append({'obligationId':oid,'kind':kind,'reason':'Required verification layer cannot be waived by this category'})
            if applicable is False and refs:raise ValueError('Inapplicable layer cannot claim case coverage')
            if applicable is True and not refs:gaps.append({'obligationId':oid,'kind':kind,'reason':'Applicable layer has no concrete case'})
            for cid in refs:
                case=plan['cases'].get(cid)
                if cid in used or not case:raise ValueError('Unknown/reused verification case binding')
                if (not cid.startswith(PREFIX[kind]+'-') or case['obligationId']!=oid or case['kind']!=kind or case['screenId']!=sid
                    or case['requirementCriterion']!=identity['criterion']):raise ValueError('Case obligation/kind/screen/oracle identity differs')
                used.add(cid)
                if kind in ('unit','ui'):mapped_srs[sid][kind].add(cid)
                if (any(not _text(case[k]) for k in ('preconditions','testData','automationTarget','boundaryOrFailurePlan'))
                    or not case['stepsDetailed'] or not case['expectedResults']):
                    gaps.append({'obligationId':oid,'caseId':cid,'reason':'Case requires authored setup, data, actions, observable results, target and boundary/failure plan'})
                if identity['criterion'] not in case['expectedResults']:
                    gaps.append({'obligationId':oid,'caseId':cid,'reason':'Criterion is missing from rendered case expected results'})
                target=case['automationTarget']
                if _text(target):
                    target=target.strip().removesuffix('()').rstrip()
                    if target in targets[kind]:raise ValueError('Aliased automation targets cannot satisfy distinct cases')
                    targets[kind].add(target)
    if used!=set(plan['cases']):raise ValueError('Unlinked test cases cannot inflate obligation coverage')
    for sid,screen in proposed_screens.items():
        original=next(s for s in srs['screens'] if s['screenId']==sid)
        if set(screen['requirementIds'])!=set(original['requirementIds']):raise ValueError('Proposed SRS requirement scope changed')
        for kind in ('unit','ui'):
            if set(screen[kind+'TestCases'])!=mapped_srs[sid][kind]:raise ValueError('Proposed SRS case IDs differ from obligation graph')
        missing=set(trees[sid])-covered[sid]
        if missing:gaps.append({'screenId':sid,'reason':'Source elements have no declared criterion binding','nodeIds':sorted(missing)})
        for nid,node in trees[sid].items():
            family=ROLES.get(node.get('role'))
            if family and family not in families[sid].get(nid,set()):
                gaps.append({'screenId':sid,'nodeId':nid,'reason':'Observed interaction lacks a matching family obligation','feature':family})
    for q in dict.fromkeys(req['openQuestions']+srs['openQuestions']+proposed['openQuestions']):gaps.append({'reason':'Open canonical question','question':q})
    return {'schemaVersion':'1.0','runtime':'flutter','status':'needs-verification-obligations' if gaps else 'needs-independent-obligation-review-and-execution',
        'planSha256':sha(plan_file),'requirementsSha256':sha(requirements_file),'historicalSrsSha256':sha(srs_file),
        'sourceArchiveSha256':report['sourceArchiveSha256'],'requirementCount':len(requirements),
        'criterionCount':sum(len(r['acceptanceCriteria']) for r in requirements.values()),'obligationCount':len(expected),
        'caseDraftCount':len(plan['cases']),'screenCount':len(screens),'obligationDefinitionsComplete':not gaps,
        'gaps':gaps,'implementationApproved':False,'semanticOracleAcceptance':False,'executionVerified':False,
        'visualAcceptance':False,'lifecycleAcceptance':False,'productionReady':False,
        'limitations':['Declared source/test graph only; cases and automation targets have not been executed',
            'Source-node coverage is a declaration, not semantic correctness or pixel fidelity',
            'Minimum layers are conservative planning policy, not permission to invent redundant assertions',
            'Non-session effects, unsupported adapters and independent visual/semantic review remain separate gates']}



def story_previews(plan):
    """Local grouped review documents; never Jira creation payloads or approval."""
    stories=[]
    for rid in sorted({o['requirementId'] for o in plan['obligations'].values()}):
        obligations={oid:o for oid,o in plan['obligations'].items() if o['requirementId']==rid}
        tests={kind:[{'caseId':cid,**case} for cid,case in plan['cases'].items()
                     if case['obligationId'] in obligations and case['kind']==kind] for kind in LAYERS}
        lines=['Requirement '+rid+' — review candidate only.',
               'Supplied criteria are reproduced as data. This is not a Jira record or implementation authorization.']
        for oid,o in obligations.items():
            lines.extend(['',oid+' / '+o['screenId'],o['criterion'],
                          'Declared source elements: '+(', '.join(o['sourceNodeIds']) or 'UNRESOLVED')])
        stories.append({'previewId':'PREVIEW-'+hashlib.sha256(rid.encode()).hexdigest()[:20].upper(),
            'requirementId':rid,'screenIds':sorted({o['screenId'] for o in obligations.values()}),
            'obligationIds':list(obligations),
            'sourceBindings':[{'obligationId':oid,'screenId':o['screenId'],**o['sourceBinding'],'sourceNodeIds':o['sourceNodeIds']} for oid,o in obligations.items()],
            'description':'\n'.join(lines),'testSubtasks':tests,
            'definitionOfDone':['Reconcile current decisions, source elements and all criterion/screen obligations',
                'Resolve test applicability and author meaningful actions, oracles and failure/boundary plans',
                'Map actual expected host/native cases and source/state visual evidence without aliases',
                'Complete independent semantic/visual review and the actual story delivery gates'],
            'jiraKey':None,'branchName':None,'jiraWriteAuthorized':False,'branchAllowed':False,'implementationApproved':False})
    return {'schemaVersion':'1.0','runtime':'flutter','status':'needs-verification-obligations',
            'stories':stories,'jiraWriteAuthorized':False,'branchAllowed':False,'executionVerified':False}


def export(plan, output):
    validate_schema('flutter-verification-obligations',plan);validate_schema('srs-model',plan['proposedSrsModel'])
    destination=Path(output)
    if destination.exists() or destination.is_symlink():raise ValueError('Preserve existing obligations; choose a fresh output directory')
    destination.mkdir(parents=True)
    atomic(destination/'verification-plan.json',plan);atomic(destination/'srs-model-draft.json',plan['proposedSrsModel'])
    atomic(destination/'jira-story-previews.json',story_previews(plan))
    atomic(destination/'case-plan-draft.json',{'schemaVersion':'1.0','cases':plan['cases'],'implementationApproved':False,'executionVerified':False})
    lines=['# Verification obligation draft','', 'Source requirements and historical SRS are data. This draft does not transfer approval or verify execution.','']
    for oid,item in plan['obligations'].items():
        lines+=['## '+oid,'',item['requirementId']+' / '+item['screenId'], '',item['criterion'],'',
                'Category/effects/source bindings and all test applicability remain authored decisions.','']
        for kind,layer in item['layers'].items():lines.append('- '+kind+': '+', '.join(layer['caseIds']))
        lines.append('')
    atomic(destination/'REVIEW.md','\n'.join(lines)+'\n')
    return {'status':'needs-verification-obligations','directory':str(destination.resolve()),'obligationCount':len(plan['obligations']),
        'caseDraftCount':len(plan['cases']),'implementationApproved':False,'executionVerified':False,'productionReady':False}
