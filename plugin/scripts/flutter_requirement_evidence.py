"""Re-read source/host/native evidence and report explicit requirement coverage.

Mapping checks establish traceability, not the semantic correctness of authored tests.
"""
import json
from pathlib import Path
from flutter_adapter import sha
from flutter_behavior_audit import audit as behavior_audit
from flutter_native import verify as native_verify
from validate_artifacts import validate_schema


def audit(import_root, repository, packet_file, host_receipt, native_receipt, requirements_file, srs_file, bindings_file):
    host = behavior_audit(import_root, repository, packet_file, host_receipt)
    native = native_verify(repository, native_receipt)
    packet = json.loads(Path(packet_file).read_text())
    requirements = json.loads(Path(requirements_file).read_text())
    validate_schema('requirements', requirements)
    srs = json.loads(Path(srs_file).read_text())
    validate_schema('srs-model', srs)
    srs_screens = {s['screenId']: s for s in srs['screens']}
    if len(srs_screens) != len(srs['screens']) or set(srs_screens) != set(host['coverage']):
        raise ValueError('Every imported screen requires exactly one SRS screen')
    bindings = json.loads(Path(bindings_file).read_text())
    if (not isinstance(bindings, dict) or set(bindings) != {'schemaVersion', 'packetSha256', 'requirementsSha256', 'srsModelSha256', 'mappings'}
        or bindings['schemaVersion'] != '1.0' or bindings['packetSha256'] != sha(packet_file)
        or bindings['requirementsSha256'] != sha(requirements_file) or bindings['srsModelSha256'] != sha(srs_file)):
        raise ValueError('Current requirement/packet hash bindings required')
    reqs = {r['id']: r for r in requirements['requirements']}
    if not reqs or len(reqs) != len(requirements['requirements']):
        raise ValueError('Nonempty unique requirement IDs required')
    for screen in srs_screens.values():
        if not set(screen['requirementIds']).issubset(reqs): raise ValueError('SRS references unknown requirement IDs')
    required = {}
    scoped_cases = {sid: {'unit': set(), 'ui': set()} for sid in host['coverage']}
    ui_details = {c['caseId']: c for story in packet['stories'].values() for c in story['testSubtasks']['ui']}
    ui_stories = {c['caseId']: story_id for story_id, story in packet['stories'].items() for c in story['testSubtasks']['ui']}
    host_tests = {(b['kind'], b['caseId']): b['testId'] for b in packet['testBindings']}
    for sid, features in host['coverage'].items():
        for feature in features.values():
            if feature:
                for scenario, cases in feature['scenarios'].items():
                    for kind in ('unit', 'ui'):
                        scoped_cases[sid][kind].update(cases[kind + 'CaseIds'])
                        if not set(cases[kind + 'CaseIds']).issubset(srs_screens[sid][kind + 'TestCases']):
                            raise ValueError('SRS must include every interaction unit/UI case ID')
                    for cid in cases['uiCaseIds']:
                        if cid in required: raise ValueError('UI case reused across screen/scenario identities')
                        required[cid] = (sid, feature['feature'], scenario)
    receipt = json.loads(Path(native_receipt).read_text())
    native_cases = {c['name']: c for c in receipt['cases']}
    if not isinstance(bindings['mappings'], list): raise ValueError('Explicit native requirement mappings required')
    used, mapped, criteria, rows = set(), set(), set(), []
    for row in bindings['mappings']:
        keys = {'requirementId', 'acceptanceCriterion', 'uiCaseId', 'nativeCaseName', 'captures'}
        if not isinstance(row, dict) or set(row) != keys: raise ValueError('Exact native requirement mapping fields required')
        rid, cid, name = row['requirementId'], row['uiCaseId'], row['nativeCaseName']
        if cid not in required or cid in mapped or name in used or name not in native_cases:
            raise ValueError('Unknown/duplicate UI case or aliased/unexecuted native case')
        sid, feature, scenario = required[cid]
        requirement = reqs.get(rid)
        if not requirement or rid not in srs_screens[sid]['requirementIds'] or sid not in requirement.get('screens', []) or row['acceptanceCriterion'] not in requirement['acceptanceCriteria']:
            raise ValueError('Requirement screen/acceptance criterion mismatch')
        if row['acceptanceCriterion'] != ui_details[cid]['interactionAssertions'][feature][scenario]:
            raise ValueError('Acceptance criterion must exactly match the Jira case scenario oracle')
        captures = row['captures']
        if (not isinstance(captures, list) or not captures or len(captures) != len(set(captures))
            or set(captures) != set(native_cases[name]['captures'])):
            raise ValueError('Requirement captures must exactly match the executed native case')
        # The SRS source node must be among this feature's exported component bindings.
        source = requirement['source']; nodes = packet['sourceBindings'][sid]['componentNodes']
        component_ids = packet['screenSpecifications'][sid]['interactionInventory'][feature]['componentIds']
        if source.get('figmaNodeId') not in {nid for component in component_ids for nid in nodes[component]}:
            raise ValueError('Requirement source node is not bound to this interaction')
        mapped.add(cid); used.add(name); criteria.add((rid, row['acceptanceCriterion']))
        scenario_cases = packet['screenSpecifications'][sid]['interactionInventory'][feature]['scenarios'][scenario]
        rows.append({**row, 'screenId': sid, 'feature': feature, 'scenario': scenario,
                     'jiraStoryId': ui_stories[cid], 'hostUiTestId': host_tests[('ui', cid)],
                     'hostUnitCases': [{'caseId': unit, 'testId': host_tests[('unit', unit)]} for unit in scenario_cases['unitCaseIds']],
                     'effectScope': packet['screenSpecifications'][sid]['interactionInventory'][feature]['effectScope']})
    gaps = list(host['gaps'])
    for sid, screen in srs_screens.items():
        for kind in ('unit', 'ui'):
            for case_id in sorted(set(screen[kind + 'TestCases']) - scoped_cases[sid][kind]):
                gaps.append({'screenId': sid, 'kind': kind, 'caseId': case_id, 'reason': 'SRS case outside this interaction adapter scope'})
    for cid in sorted(set(required) - mapped): gaps.append({'uiCaseId': cid, 'reason': 'No native requirement mapping'})
    for rid, req in reqs.items():
        for criterion in req['acceptanceCriteria']:
            if (rid, criterion) not in criteria:
                gaps.append({'requirementId': rid, 'acceptanceCriterion': criterion, 'reason': 'No mapped native criterion evidence'})
        if req['source']['kind'] in ('unknown', 'assumed'):
            gaps.append({'requirementId': rid, 'reason': 'Unresolved requirement source'})
    for question in requirements['openQuestions'] + srs['openQuestions']: gaps.append({'reason': 'Open requirements question', 'question': question})
    validate_schema('flutter-native-requirement-bindings', bindings)
    return {'schemaVersion': '1.0', 'runtime': 'flutter',
            'status': 'needs-requirement-evidence' if gaps else 'native-requirement-mappings-verified',
            'requirementsSha256': sha(requirements_file), 'srsModelSha256': sha(srs_file), 'packetSha256': sha(packet_file),
            'bindingsSha256': sha(bindings_file), 'hostReceiptSha256': sha(host_receipt),
            'nativeReceiptSha256': native['receiptSha256'], 'sourceArchiveSha256': host['sourceArchiveSha256'],
            'requirementCount': len(reqs), 'requiredNativeCaseCount': len(required), 'mappedNativeCaseCount': len(mapped),
            'unusedNativeCaseNames': sorted(set(native_cases) - used), 'mappings': rows, 'gaps': gaps,
            'nativeScenarioMappingsVerified': mapped == set(required), 'semanticOracleAcceptance': False,
            'visualAcceptance': False, 'backendVerified': False, 'coldRelaunchVerified': False,
            'lifecycleAcceptance': False, 'productionReady': False,
            'limitations': ['Local consistency and explicit traceability only; authored assertions need independent review',
                            'Native scenario mappings do not establish durable, provider or permission effects',
                            'Static/navigation/visual and unmodeled requirements remain separately qualified']}
