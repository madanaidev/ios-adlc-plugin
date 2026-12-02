"""Create unresolved, source-bound planning candidates without migrating approval."""
import copy
import json
import math
from pathlib import Path
from PIL import Image
from adlc import atomic
from flutter_adapter import sha
from flutter_behavior_audit import prepare
from flutter_design_readiness import inspect
from interaction_contract import validate
from validate_artifacts import validate_schema


def _check_geometry(import_root, screen):
    viewport = screen['designViewport']; w,h = viewport['w'],viewport['h']
    if any(type(v) not in (int,float) or not math.isfinite(v) or v <= 0 for v in (w,h)):
        raise ValueError('Finite positive source viewport required')
    with Image.open(Path(import_root)/'evidence'/screen['reference']['path']) as image:
        if image.format != 'PNG' or image.width/w not in (1,2,3,4) or image.width/w != image.height/h:
            raise ValueError('Imported reference geometry differs from source viewport')
        image.verify()


def draft(import_root, requirements_file, srs_file, specs_file, stories_file, width, height):
    if any(type(v) is not int or v <= 0 for v in (width, height)):
        raise ValueError('Explicit positive integer device viewport required')
    report = inspect(import_root)
    req = json.loads(Path(requirements_file).read_text()); validate_schema('requirements', req)
    srs = json.loads(Path(srs_file).read_text()); validate_schema('srs-model', srs)
    specs = json.loads(Path(specs_file).read_text()); stories = json.loads(Path(stories_file).read_text())
    validate(specs, stories)
    reqs = {r['id']: r for r in req['requirements']}
    if not reqs or len(reqs) != len(req['requirements']): raise ValueError('Unique nonempty requirements required')
    known = {s['screenId'] for s in report['screens']}
    if any(not r.get('screens') or not set(r['screens']).issubset(known) for r in reqs.values()):
        raise ValueError('Requirements must declare imported screens')
    srs_ids = [s['screenId'] for s in srs['screens']]
    if len(srs_ids) != len(set(srs_ids)) or set(srs_ids) != known:
        raise ValueError('SRS must cover every imported screen exactly once')
    for screen in report['screens']: _check_geometry(import_root, screen)
    for spec in specs.values():
        if len({c['id'] for c in spec['components']}) != len(spec['components']):
            raise ValueError('Distinct specification component IDs required')
    packet = prepare(import_root, specs)  # Reset applicability/source/effects; never inherit approval.
    packet['stories'] = copy.deepcopy(stories)
    cases = []
    for story_id, story in stories.items():
        for kind in ('unit', 'ui'):
            for case in story['testSubtasks'][kind]:
                cases.append({'storyId': story_id, 'kind': kind, 'caseId': case['caseId'],
                    'requirementIds': list(story.get('requirementIds', [])), 'screenIds': case.get('screenIds', []),
                    'expectedResults': case.get('expectedResults', []), 'automationName': case.get('automationName'),
                    'runtimeCompatibilityVerified': False})
    mapping_rows = []
    for rid, requirement in reqs.items():
        for criterion in requirement['acceptanceCriteria']:
            related = [c for c in cases if rid in c['requirementIds'] and set(requirement['screens']).intersection(c['screenIds'])]
            exact = [c for c in related if criterion in c['expectedResults']]
            mapping_rows.append({'requirementId': rid, 'acceptanceCriterion': criterion,
                'exactTextCandidates': exact, 'relatedCaseCandidates': related,
                'hostTestId': None, 'nativeCaseName': None, 'status': 'needs-current-runtime-and-oracle-review'})
    proposals = []
    for screen in srs['screens']:
        sid = screen['screenId']; row = {'screenId': sid}
        for kind in ('unit', 'ui'):
            candidates = sorted({c['caseId'] for c in cases if c['kind'] == kind and sid in c['screenIds']})
            row[kind] = {'historicalSrsCaseIds': screen[kind+'TestCases'], 'declaredStoryCaseCandidates': candidates,
                         'undeclaredSrsCaseIds': sorted(set(screen[kind+'TestCases']) - set(candidates))}
        proposals.append(row)
    scroll = {'schemaVersion': '1.0', 'sourceArchiveSha256': report['sourceArchiveSha256'],
        'importModelSha256': report['importModelSha256'], 'viewport': {'width': width, 'height': height}, 'screens': {}}
    for screen in report['screens']:
        same = screen['designViewport'] == {'w': width, 'h': height}
        scroll['screens'][screen['screenId']] = {'figmaNodeId': screen['figmaNodeId'],
            'sourceSha256': screen['source']['sha256'], 'referenceSha256': screen['reference']['sha256'],
            'states': [{'id': name, 'contentOffsetY': 0 if same else None, 'fixedNodeIds': None,
                        'sourceNodeIds': [], 'reference': None, 'nativeCaptureName': None}
                       for name in (['full-frame'] if same else ['top', 'bottom'])]}
    reconciliation = {'schemaVersion': '1.0', 'runtime': 'flutter', 'status': 'needs-current-evidence-plan-review',
        'sourceArchiveSha256': report['sourceArchiveSha256'],
        'historicalInputHashes': {name: sha(path) for name, path in [('requirements',requirements_file),('srs-model',srs_file),('specifications',specs_file),('stories',stories_file)]},
        'criterionCandidates': mapping_rows, 'srsCaseReconciliation': proposals,
        'implementationApproved': False, 'requirementsVerified': False, 'productionReady': False,
        'limitations': ['Candidate text associations are not verified execution mappings',
            'Historical case details remain data; their approval/destination/runtime assertions are not transferred',
            'All behavior applicability, component source bindings and executable bindings require current review']}
    return {'reconciliation.json': reconciliation, 'behavior-packet-draft.json': packet, 'scroll-reference-plan.json': scroll}


def write_draft(output, documents):
    output = Path(output)
    if output.exists(): raise ValueError('Preserve existing evidence plan; choose a fresh output directory')
    output.mkdir(parents=True)
    for name, document in documents.items(): atomic(output/name, document)
    return {'status': 'needs-current-evidence-plan-review', 'directory': str(output.resolve()),
            'files': {name: sha(output/name) for name in documents}, 'implementationApproved': False, 'productionReady': False}


def audit_references(import_root, plan_file, reference_root):
    report = inspect(import_root); screens = {s['screenId']: s for s in report['screens']}
    plan = json.loads(Path(plan_file).read_text()); validate_schema('flutter-scroll-reference-plan', plan)
    if (plan['sourceArchiveSha256'] != report['sourceArchiveSha256'] or plan['importModelSha256'] != report['importModelSha256']
        or set(plan['screens']) != set(screens)):
        raise ValueError('Current full import identity and all screens required for reference plan')
    width, height = plan['viewport']['width'], plan['viewport']['height']
    reference_root = Path(reference_root).resolve(); gaps, states, all_captures = [], [], set()
    for sid, screen in screens.items():
        _check_geometry(import_root, screen)
        item = plan['screens'][sid]
        if any(item[k] != value for k,value in [('figmaNodeId',screen['figmaNodeId']),('sourceSha256',screen['source']['sha256']),('referenceSha256',screen['reference']['sha256'])]):
            raise ValueError('Stale scroll source/reference binding: ' + sid)
        tree = json.loads((Path(import_root)/'evidence'/screen['source']['path']).read_text())['tree']
        nodes = set()
        def walk(node):
            if node['id'] in nodes: raise ValueError('Ambiguous scroll source node')
            nodes.add(node['id'])
            for child in node.get('children', []): walk(child)
        walk(tree)
        names, captures, covered, offsets, fixed_sets = set(), set(), set(), [], []
        source_h = screen['designViewport']['h']
        if screen['designViewport']['w'] != width or source_h < height:
            gaps.append({'screenId':sid,'reason':'Explicit responsive reference contract needed; no viewport stretching'})
        for state in item['states']:
            name = state['id']
            if name in names: raise ValueError('Distinct scroll state IDs required')
            names.add(name); offset = state['contentOffsetY']; fixed = state['fixedNodeIds']
            if offset is None: gaps.append({'screenId':sid,'stateId':name,'reason':'Measured content offset missing'})
            elif not math.isfinite(offset) or offset > max(0,source_h-height): raise ValueError('Scroll offset escapes exported content')
            else: offsets.append(offset)
            if fixed is None: gaps.append({'screenId':sid,'stateId':name,'reason':'Explicit fixed-node contract missing (empty list means reviewed none)'})
            elif not set(fixed).issubset(nodes): raise ValueError('Unknown fixed source node')
            else: fixed_sets.append(set(fixed))
            if not set(state['sourceNodeIds']).issubset(nodes): raise ValueError('Unknown scroll content source node')
            covered.update(state['sourceNodeIds']); covered.update(fixed or [])
            capture = state['nativeCaptureName']
            if capture is None: gaps.append({'screenId':sid,'stateId':name,'reason':'Native state capture binding missing'})
            elif capture in all_captures: raise ValueError('Distinct native captures required for distinct states')
            else: captures.add(capture); all_captures.add(capture)
            reference = state['reference']; digest = None
            if reference is None: gaps.append({'screenId':sid,'stateId':name,'reason':'Explicit authored viewport reference missing'})
            else:
                relative = Path(reference['path']); path = reference_root/relative
                if relative.is_absolute() or path.is_symlink() or not path.resolve().is_relative_to(reference_root) or not path.is_file():
                    raise ValueError('Viewport reference missing or escapes explicit reference root')
                digest = sha(path)
                if digest != reference['sha256']: raise ValueError('Viewport reference changed')
                with Image.open(path) as image:
                    density = image.width/width
                    if image.format != 'PNG' or density not in (1,2,3,4) or image.height/height != density:
                        raise ValueError('Explicit reference must retain the declared native viewport density')
                    image.verify()
            states.append({'screenId':sid,'stateId':name,'referenceSha256':digest,'nativeCaptureName':capture,'runtimeStateVerified':False})
        if fixed_sets and any(s != fixed_sets[0] for s in fixed_sets):
            gaps.append({'screenId':sid,'reason':'Fixed-node contracts differ across states; explicit layout review required'})
        if source_h > height and (0 not in offsets or source_h-height not in offsets):
            gaps.append({'screenId':sid,'reason':'Full scroll extent endpoints are not declared; top/bottom names are not measurements'})
        if covered != nodes: gaps.append({'screenId':sid,'reason':'Source nodes lack a declared state mapping','nodeIds':sorted(nodes-covered)})
    return {'schemaVersion':'1.0','runtime':'flutter','status':'needs-scroll-reference-evidence' if gaps else 'needs-independent-reference-and-runtime-review',
        'planSha256':sha(plan_file),'sourceArchiveSha256':report['sourceArchiveSha256'],'screenCount':len(screens),
        'stateCount':len(states),'states':states,'gaps':gaps,'referenceContractsComplete':not gaps,
        'runtimeStateVerified':False,'visualAcceptance':False,'lifecycleAcceptance':False,'productionReady':False,
        'limitations':['Declared source/geometry/file consistency only; not image derivation or independent approval',
            'Capture names are planned bindings; this audit does not verify native scroll positions or fixed-region behavior',
            'No references are generated, cropped or stitched; full native visual gaps remain open']}
