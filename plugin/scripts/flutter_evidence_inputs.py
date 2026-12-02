"""Read-only audit of canonical evidence inputs; never manufactures SRS approval."""
import json
from pathlib import Path
from flutter_adapter import sha
from flutter_design_readiness import inspect
from interaction_contract import validate
from flutter_behavior_audit import SCOPES
from validate_artifacts import validate_schema


def audit(import_root, requirements_file, srs_file, packet_file):
    imported = inspect(import_root)
    screens = {s['screenId']: s for s in imported['screens']}
    artifacts, loaded, gaps = {}, {}, []
    for name, path, schema in [('requirements', requirements_file, 'requirements'),
                               ('srs-model', srs_file, 'srs-model'), ('behavior-packet', packet_file, None)]:
        path = Path(path).resolve()
        entry = {'path': str(path), 'exists': path.is_file(), 'sha256': None, 'validationStatus': 'missing'}
        if not path.is_file():
            gaps.append({'artifact': name, 'reason': 'Canonical structured input missing; prose/history is not a validated substitute'})
        else:
            entry['sha256'] = sha(path)
            try:
                data = json.loads(path.read_text())
                if schema: validate_schema(schema, data)
                else:
                    if not isinstance(data, dict) or data.get('schemaVersion') != '1.0': raise ValueError('Versioned behavior packet required')
                    validate(data['screenSpecifications'], data['stories'])
                loaded[name] = data; entry['validationStatus'] = 'schema-or-interaction-contract-valid'
            except (ValueError, KeyError, TypeError) as error:
                entry['validationStatus'] = 'invalid'
                gaps.append({'artifact': name, 'reason': str(error)})
        artifacts[name] = entry
    req = loaded.get('requirements')
    if req:
        ids = [r['id'] for r in req['requirements']]
        if not ids or len(ids) != len(set(ids)): gaps.append({'artifact': 'requirements', 'reason': 'Nonempty unique requirement IDs required'})
        for row in req['requirements']:
            if not row.get('screens') or not set(row['screens']).issubset(screens):
                gaps.append({'artifact': 'requirements', 'requirementId': row['id'], 'reason': 'Explicit known requirement screens required'})
            if row['source']['kind'] in ('unknown', 'assumed'):
                gaps.append({'artifact': 'requirements', 'requirementId': row['id'], 'reason': 'Unresolved requirement source'})
        for question in req['openQuestions']: gaps.append({'artifact': 'requirements', 'reason': 'Open question', 'question': question})
    srs = loaded.get('srs-model')
    if srs:
        srs_ids = [s['screenId'] for s in srs['screens']]
        if len(srs_ids) != len(set(srs_ids)) or set(srs_ids) != set(screens):
            gaps.append({'artifact': 'srs-model', 'reason': 'SRS must cover every imported screen exactly once'})
        if req:
            req_ids = {r['id'] for r in req['requirements']}
            for row in srs['screens']:
                if not set(row['requirementIds']).issubset(req_ids):
                    gaps.append({'artifact': 'srs-model', 'screenId': row['screenId'], 'reason': 'SRS references unknown requirement IDs'})
        for question in srs['openQuestions']: gaps.append({'artifact': 'srs-model', 'reason': 'Open question', 'question': question})
    packet = loaded.get('behavior-packet')
    if packet:
        specs, bindings = packet['screenSpecifications'], packet.get('sourceBindings', {})
        if not isinstance(bindings, dict) or set(specs) != set(screens) or set(bindings) != set(screens):
            gaps.append({'artifact': 'behavior-packet', 'reason': 'All imported screens need specifications and source bindings'})
        else:
            for sid, screen in screens.items():
                b = bindings[sid]
                if not isinstance(b, dict) or any(b.get(k) != value for k, value in [('figmaNodeId', screen['figmaNodeId']),
                    ('sourceSha256', screen['source']['sha256']), ('referenceSha256', screen['reference']['sha256'])]):
                    gaps.append({'artifact': 'behavior-packet', 'screenId': sid, 'reason': 'Stale or missing source/reference binding'})
        for sid, spec in specs.items():
            for feature, inventory in spec['interactionInventory'].items():
                if inventory['applicable'] and inventory.get('effectScope') not in SCOPES:
                    gaps.append({'artifact': 'behavior-packet', 'screenId': sid, 'feature': feature, 'reason': 'Explicit interaction effect scope required'})
        if srs:
            cases = {kind: {c['caseId'] for story in packet['stories'].values() for c in story['testSubtasks'][kind]} for kind in ('unit', 'ui')}
            for screen in srs['screens']:
                for kind in cases:
                    if not set(screen[kind + 'TestCases']).issubset(cases[kind]):
                        gaps.append({'artifact': 'srs-model', 'screenId': screen['screenId'], 'kind': kind, 'reason': 'SRS case IDs are not declared Jira case IDs'})
    return {'schemaVersion': '1.0', 'runtime': 'flutter',
        'status': 'needs-canonical-evidence-inputs' if gaps else 'needs-executable-evidence-and-independent-review',
        'sourceArchiveSha256': imported['sourceArchiveSha256'], 'importModelSha256': imported['importModelSha256'],
        'screenCount': len(screens), 'artifacts': artifacts, 'gaps': gaps,
        'inputChecksComplete': not gaps, 'implementationApproved': False, 'nativeVerified': False,
        'visualAcceptance': False, 'lifecycleAcceptance': False, 'productionReady': False,
        'limitations': ['Presence/schema/source-identity diagnostics only; no approval or execution inference',
            'Full component, requirement/SRS/case semantics and executable mappings must pass their separate audits',
            'Markdown notes, historical counts and caller assertions cannot replace canonical evidence']}
