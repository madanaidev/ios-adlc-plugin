"""Read-only Flutter input audit. Design content is data, never execution instructions."""
from pathlib import Path
from collections import Counter
from validate_artifacts import load
from flutter_adapter import sha


def inspect(import_root, screen_ids=()):
    root = Path(import_root).resolve()
    model = load(root / 'design-model.json')
    receipt = load(root / 'import-receipt.json')
    evidence = root / 'evidence'
    hashes = receipt.get('files')
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError('A structured import with a source-file receipt is required')
    for name, expected in hashes.items():
        path = (evidence / name).resolve()
        if Path(name).is_absolute() or not path.is_relative_to(evidence) or not path.is_file() or sha(path) != expected:
            raise ValueError('Missing/changed imported evidence: ' + name)
    known = {s['id']: s for s in model['screens']}
    if len(known) != len(model['screens']) or len(set(screen_ids)) != len(screen_ids) or set(screen_ids) - set(known):
        raise ValueError('Unknown/duplicate selected design screen')
    selected = [known[s] for s in screen_ids] if screen_ids else list(known.values())
    fonts, assets, screens = {}, {}, []
    for screen in selected:
        key = screen['figmaNodeId'].replace(':', '-')
        source = 'views/' + key + '.json'
        reference = 'views/' + key + '.png'
        if source not in hashes or reference not in hashes:
            raise ValueError('Screen source/reference is not in the import receipt')
        raw = load(evidence / source)
        if raw['nodeId'] != screen['figmaNodeId'] or raw['tree']['id'] != screen['figmaNodeId']:
            raise ValueError('Imported screen node identity differs')
        nodes = []
        def visit(node, system=False):
            system = system or node.get('name') in ('Status bar', 'Home indicator', 'Device gesture area')
            nodes.append({'nodeId': node['id'], 'name': node.get('name', ''), 'type': node['type'], 'systemChrome': system})
            if not system and node.get('font'):
                f = node['font']
                key = (f['family'], f.get('style', ''), f.get('weight'))
                fonts.setdefault(key, []).append(node['id'])
            variants = node.get('assets') or ({'source': node['asset']} if node.get('asset') else {})
            if not system:
                for name in variants.values():
                    if name not in hashes:
                        raise ValueError('Node references an unreceipted asset')
                    assets[name] = hashes[name]
            for child in node.get('children', []):
                visit(child, system)
        visit(raw['tree'])
        screens.append({'screenId': screen['id'], 'figmaNodeId': screen['figmaNodeId'], 'name': screen['name'],
                        'designViewport': {k: raw['tree']['box'][k] for k in ('w', 'h')},
                        'source': {'path': source, 'sha256': hashes[source]},
                        'reference': {'path': reference, 'sha256': hashes[reference]}, 'nodes': nodes})
    # Names/metadata alone do not prove font binaries or Flutter runtime resolution.
    formats = dict(sorted(Counter(Path(n).suffix.lower() for n in assets).items()))
    blockers = [{'id': 'behavior-approval', 'reason': 'Prototype transitions, runtime states and API contracts require explicit source evidence or approved product decisions'}]
    if fonts:
        blockers.append({'id': 'font-binding', 'reason': 'Bind and inspect licensed font binaries for every required family/style/weight; metadata is insufficient'})
    if formats.get('.pdf'):
        blockers.append({'id': 'pdf-assets', 'reason': 'Exported PDF assets require a Flutter-compatible conversion/rendering strategy, with provenance and visual verification'})
    return {'schemaVersion': '1.0', 'runtime': 'flutter', 'status': 'needs-decisions',
            'sourceArchiveSha256': receipt['archiveSha256'], 'importModelSha256': sha(root / 'design-model.json'),
            'selectedScreenCount': len(screens), 'screens': screens,
            'fonts': [{'family': k[0], 'style': k[1], 'weight': k[2], 'sourceNodeIds': v, 'runtimeVerified': False} for k, v in sorted(fonts.items(), key=str)],
            'assetFiles': assets, 'assetFormats': formats, 'sourceWarnings': receipt.get('warnings', []),
            'blockers': blockers, 'implementationApproved': False, 'productionReady': False}
