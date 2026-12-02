"""Design-neutral bridge from interaction plans to re-read Flutter host results.

This is a local consistency audit, not native, provider or release attestation.
"""
import copy
import json
from pathlib import Path
from flutter_adapter import parse_test_events, sha, source_snapshot
from flutter_design_readiness import inspect
from interaction_contract import validate, draft, ROLES, FEATURES

SCOPES = {'session-local', 'durable-local', 'remote', 'native-permission'}
MAX_HOST_RECEIPT_BYTES = 16 * 1024 * 1024


def _command_tests(command,expected,repository,recorded):
    argv=command['argv']
    if (len(argv)<5 or not argv[0].strip() or any('\x00' in v for v in argv)
            or argv[1:4]!=['test','--no-pub','--machine']):
        raise ValueError('Host command must bind the explicit no-pub machine test invocation')
    selected=argv[4:]
    if selected[0].startswith('--dart-define=CAPTURE_DIR='):
        value=selected[0].split('=',2)[2];capture=Path(value)
        if not capture.is_absolute() or capture.resolve().is_relative_to(recorded):
            raise ValueError('Host capture command must remain outside recorded app sources')
        selected=selected[1:]
    if not selected or len(set(selected))!=len(selected):raise ValueError('Unique explicit host command test files required')
    for relative in selected:
        path=(repository/relative).resolve()
        if (Path(relative).is_absolute() or relative!=Path(relative).as_posix() or '..' in Path(relative).parts
                or not relative.endswith('_test.dart') or not path.is_relative_to(repository/'test') or not path.is_file()):
            raise ValueError('Host command test paths differ from contained selected test sources')
    planned=set()
    for identifier in expected:
        path,separator,name=identifier.partition('::')
        if not separator or not name.strip():raise ValueError('Expected host IDs require full file::test names')
        planned.add(path)
    if planned!=set(selected):raise ValueError('Host command selected files differ from expected case sources')
    return set(selected)


def prepare(import_root, specifications):
    report = inspect(import_root)
    screens = {s['screenId']: s for s in report['screens']}
    if not isinstance(specifications, dict) or set(specifications) != set(screens):
        raise ValueError('Specifications must cover every imported screen exactly')
    specs = copy.deepcopy(specifications)
    inventories = draft(specs)
    for sid in specs:
        specs[sid]['interactionInventory'] = inventories[sid]
        for item in inventories[sid].values(): item['effectScope'] = 'unknown'
    return {'schemaVersion': '1.0', 'screenSpecifications': specs, 'stories': {},
            'sourceBindings': {sid: {'figmaNodeId': s['figmaNodeId'],
                'sourceSha256': s['source']['sha256'], 'referenceSha256': s['reference']['sha256'],
                'componentNodes': {c['id']: [] for c in specs[sid]['components']}}
                for sid, s in screens.items()}, 'testBindings': []}


def verify_receipt(repository, receipt_file, *, recorded_repository=None, relocated_evidence=False):
    repo = Path(repository).resolve()
    recorded = Path(recorded_repository).resolve() if recorded_repository is not None else repo
    raw_path=Path(receipt_file)
    if raw_path.is_symlink():raise ValueError('Host receipt symlink is not execution evidence')
    path = raw_path.resolve()
    if path.is_relative_to(repo): raise ValueError('Host evidence must be outside the source repository')
    if path.stat().st_size>MAX_HOST_RECEIPT_BYTES:raise ValueError('Host receipt exceeds size limit')
    receipt = json.loads(path.read_text())
    if (not isinstance(receipt,dict) or receipt.get('schemaVersion') != '1.0' or receipt.get('runtime') != 'flutter'
        or receipt.get('target') != 'host' or receipt.get('scope') != 'experimental-host-tests'
        or receipt.get('status') != 'passed' or receipt.get('productionReady') is not False
        or receipt.get('lifecycleAcceptance') is not False
        or Path(receipt.get('repository', '')).resolve() != recorded):
        raise ValueError('Only scoped Flutter host receipts are accepted')
    from validate_artifacts import validate_schema
    validate_schema('flutter-host-test-receipt',receipt)
    if any(not receipt['sdk'][name].strip() for name in ('frameworkVersion','dartSdkVersion','frameworkRevision')):
        raise ValueError('Host SDK identity cannot be blank')
    if receipt.get('sourceFiles') != source_snapshot(repo):
        raise ValueError('Host receipt is stale for current app/test/config sources')
    command = receipt['command']
    if type(command.get('exitCode')) is not int or command['exitCode'] != 0:
        raise ValueError('Host command did not succeed')
    selected=_command_tests(command,receipt['expectedTestIds'],repo,recorded)
    for key in ('stdout', 'stderr'):
        if relocated_evidence:
            original_log = Path(command[key])
            expected_name = 'tests.jsonl' if key == 'stdout' else 'stderr.log'
            if original_log.name != expected_name or Path(command['stdout']).parent != Path(command['stderr']).parent:
                raise ValueError('Unsupported relocated host evidence log layout')
            log = path.parent / expected_name
        else:
            raw_log=Path(command[key])
            if not raw_log.is_absolute() or raw_log.is_symlink():raise ValueError('Host log missing, escaped or linked')
            log = raw_log.resolve()
        expected_name='tests.jsonl' if key=='stdout' else 'stderr.log'
        if log != path.parent/expected_name or log.is_symlink() or not log.is_file() or sha(log) != command.get(key + 'Sha256'):
            raise ValueError('Host log missing, escaped or changed')
    events = parse_test_events(path.parent/'tests.jsonl' if relocated_evidence else command['stdout'], repo, receipt['expectedTestIds'], recorded_repository=recorded)
    if receipt.get('tests') != events:
        raise ValueError('Claimed host tests differ from re-read machine events')
    if {r['id'].split('::',1)[0] for r in events}!=selected:
        raise ValueError('Executed host source files differ from the command selection')
    return {r['id'] for r in events}, receipt


def audit(import_root, repository, packet_file, receipt_file):
    root = Path(import_root).resolve()
    report = inspect(root)
    packet = json.loads(Path(packet_file).read_text())
    if packet.get('schemaVersion') != '1.0': raise ValueError('Unsupported behavior packet version')
    specs, stories = packet['screenSpecifications'], packet['stories']
    screens = {s['screenId']: s for s in report['screens']}
    bindings = packet['sourceBindings']
    if set(specs) != set(screens) or set(bindings) != set(screens):
        raise ValueError('Every imported screen must be planned and source-bound')
    coverage = validate(specs, stories)
    gaps = []
    for sid, screen in screens.items():
        binding = bindings[sid]
        if (binding.get('figmaNodeId') != screen['figmaNodeId']
            or binding.get('sourceSha256') != screen['source']['sha256']
            or binding.get('referenceSha256') != screen['reference']['sha256']):
            raise ValueError('Stale source/reference binding: ' + sid)
        tree = json.loads((root / 'evidence' / screen['source']['path']).read_text())['tree']
        nodes = {}
        def walk(node):
            if node['id'] in nodes: raise ValueError('Ambiguous source node identity')
            nodes[node['id']] = node
            for child in node.get('children', []): walk(child)
        walk(tree)
        components = {c['id']: c for c in specs[sid]['components']}
        if len(components) != len(specs[sid]['components']) or set(binding['componentNodes']) != set(components):
            raise ValueError('Every specification component needs one source binding')
        node_components = {}
        for cid, ids in binding['componentNodes'].items():
            if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)) or not set(ids).issubset(nodes):
                raise ValueError('Missing/unknown/duplicate component source nodes')
            for nid in ids: node_components.setdefault(nid, []).append(cid)
        # Explicit exported roles cannot disappear through a normalized spec's omission.
        # Names alone are deliberately not treated as definitive behavior evidence.
        for nid, node in nodes.items():
            feature = ROLES.get(node.get('role'))
            if feature and not any(ROLES.get(components[c].get('role')) == feature for c in node_components.get(nid, [])):
                raise ValueError('Observed source interaction omitted: ' + nid)
        for feature, item in specs[sid]['interactionInventory'].items():
            if item['applicable']:
                scope = item.get('effectScope')
                if scope not in SCOPES: raise ValueError('Explicit interaction effectScope required: ' + feature)
                if scope != 'session-local':
                    gaps.append({'screenId': sid, 'feature': feature, 'scope': scope,
                                 'reason': 'Host output cannot establish native persistence, provider mutation or permission success'})
    passed, receipt = verify_receipt(repository, receipt_file)
    required = set()
    for screen in coverage.values():
        for feature in screen.values():
            if feature is not None:
                for scenario in feature['scenarios'].values():
                    for kind in ('unit', 'ui'):
                        required.update((kind, cid) for cid in scenario[kind + 'CaseIds'])
    test_bindings = packet['testBindings']
    if not isinstance(test_bindings, list): raise ValueError('Explicit testBindings list required')
    mapped, used = set(), set()
    for item in test_bindings:
        key = (item['kind'], item['caseId'])
        test_id = item['testId']
        if key not in required or key in mapped or test_id in used:
            raise ValueError('Unknown/duplicate case or aliased executable test binding')
        if test_id not in passed or test_id not in receipt['expectedTestIds']:
            raise ValueError('Planned case was not executed successfully as an expected case: ' + item['caseId'])
        mapped.add(key); used.add(test_id)
    if mapped != required: raise ValueError('Executed interaction scenario coverage is incomplete')
    return {'schemaVersion': '1.0', 'runtime': 'flutter',
            'status': 'needs-native-or-integration-evidence' if gaps else 'host-coverage-verified',
            'screenCount': len(screens), 'interactionCaseCount': len(required),
            'packetSha256': sha(packet_file), 'hostReceiptSha256': sha(receipt_file),
            'sourceArchiveSha256': report['sourceArchiveSha256'],
            'hostScenarioMappingsVerified': True, 'nativeVerified': False,
            'visualAcceptance': False, 'lifecycleAcceptance': False, 'productionReady': False,
            'gaps': gaps, 'coverage': coverage,
            'provenance': 'Local receipt and logs re-read; not trusted CI/provider attestation',
            'limitations': ['Authored scenario oracles and source classifications still require independent review',
                            'Unexported interactions cannot be inferred absent; unknown behavior remains a requirements gap',
                            'Static screens, tab navigation and visual coverage require their separate screen/render audits']}
