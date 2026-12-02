"""Audit complete imported-screen bindings; this inventory is not runtime acceptance."""
import argparse
import json
from pathlib import Path
from flutter_design_readiness import inspect
from flutter_adapter import sha
from visual_corrections import validate, validate_text_runs, validate_asset_geometry


def validate_bindings(trees, bindings):
    if not isinstance(bindings, list) or len(bindings) != len(trees):
        raise ValueError('Every imported screen needs exactly one binding')
    seen = set()
    for binding in bindings:
        sid = binding['figmaNodeId']
        if sid not in trees or sid in seen or not isinstance(binding.get('route'), str) or not binding['route'].strip():
            raise ValueError('Unknown/duplicate screen or missing route')
        seen.add(sid)
        sections = {n['id']: n for n in trees[sid].get('children', [])}
        content = binding.get('contentSectionIds', [])
        chrome = binding.get('systemChromeSectionIds', [])
        nav = binding.get('bottomNavigationNodeId')
        observed_tabs = {nid for nid, node in sections.items()
            if node.get('role') in ('tab-bar', 'bottom-navigation', 'bottom-tab-bar')
            or node.get('name', '').strip().lower().replace('-', ' ').replace('_', ' ')
               in ('bottom navigation', 'bottom tab bar', 'tab bar', 'tabbar', 'bottomnavigation')}
        if observed_tabs and observed_tabs != {nav}:
            raise ValueError('Observed tab bar must be explicitly bound as navigation, never hidden in content/chrome')
        combined = content + chrome + ([nav] if nav else [])
        if len(combined) != len(set(combined)) or set(combined) != set(sections):
            raise ValueError('Screen sections omitted, duplicated or unknown')
        if not content or not isinstance(binding.get('verificationTest'), str) or not binding['verificationTest'].strip():
            raise ValueError('Content and executable verification identity required')
        if chrome and not binding.get('systemChromeReason', '').strip():
            raise ValueError('System chrome exclusions need explicit rationale')
        # A declared chrome exclusion cannot hide an observed navigation section.
        for nid in chrome:
            name = sections[nid].get('name', '').lower()
            if any(token in name for token in ('navigation', 'tab bar', 'tabbar')):
                raise ValueError('Navigation cannot be excluded as system chrome')
    return seen


def audit(import_root, app_root, binding_file):
    root, app = Path(import_root).resolve(), Path(app_root).resolve()
    report = inspect(root)  # Re-read immutable import receipts and hashes.
    trees = {s['figmaNodeId']: json.loads((root / 'evidence' / s['source']['path']).read_text())['tree'] for s in report['screens']}
    bindings = json.loads(Path(binding_file).read_text())['screens']
    validate_bindings(trees, bindings)
    data_file = app / 'assets/design.json'
    data = json.loads(data_file.read_text())
    projected = data['screens']
    if len(projected) != len(trees) or {s['id'] for s in projected} != set(trees):
        raise ValueError('App omits or duplicates imported screens')
    if any(screen != trees[screen['id']] for screen in projected):
        raise ValueError('Raw projected source differs; keep corrections separate')
    manifest = json.loads((app / 'assets/resource-manifest.json').read_text())
    if data.get('visualCorrections'): validate(root, list(data['visualCorrections'].values()))
    validate_text_runs(root, data.get('textRunCandidates', {}))
    owners = {}
    ambiguous = set()
    for source in report['screens']:
        def bind(node):
            nid = node['id']
            if nid in owners: ambiguous.add(nid)
            owners[nid] = (node, source['source']['sha256'], source['reference']['sha256'])
            for child in node.get('children', []): bind(child)
        bind(trees[source['figmaNodeId']])
    for nid in ambiguous: owners.pop(nid)
    validate_asset_geometry(data.get('assetGeometryCandidates', {}), owners, manifest)
    checked = set()
    def walk(node):
        if 'asset' in node:
            relative = node['asset']
            entry = manifest['assets'][relative]
            path = (app / data['assetBindings'][relative]).resolve()
            if not path.is_relative_to(app) or not path.is_file():
                raise ValueError('App asset missing or outside app')
            if entry['sourceSha256'] != report['assetFiles'][relative] or sha(path) != entry['sha256']:
                raise ValueError('Asset provenance/output hash differs')
            checked.add(relative)
        for child in node.get('children', []): walk(child)
    for binding in bindings:
        sections = {n['id']: n for n in trees[binding['figmaNodeId']]['children']}
        for nid in binding['contentSectionIds'] + ([binding['bottomNavigationNodeId']] if binding.get('bottomNavigationNodeId') else []):
            walk(sections[nid])
    return {'screenCount': len(trees), 'assetCount': len(checked), 'bindings': bindings,
            'appDesignSha256': sha(data_file), 'bindingSha256': sha(binding_file),
            'inventoryComplete': True, 'runtimeVerified': False, 'visualAcceptance': False,
            'productionReady': False, 'note': 'Structure/provenance only. Execute every declared route and compare captures independently.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--import-root', required=True); p.add_argument('--app-root', required=True)
    p.add_argument('--bindings', required=True); p.add_argument('--output', required=True)
    a = p.parse_args()
    result = audit(a.import_root, a.app_root, a.bindings)
    Path(a.output).write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__': main()
