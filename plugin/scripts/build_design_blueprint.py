#!/usr/bin/env python3
"""Preserve raw design geometry/resources in a deterministic implementation contract."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stable_id(prefix, value):
    return prefix + hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()[:16]


def safe(root, relative):
    p = (root / relative).resolve()
    if not p.is_relative_to(root.resolve()) or not p.is_file():
        raise ValueError('Missing/unsafe source evidence: ' + str(relative))
    return p


def build(import_root, output):
    imported = Path(import_root).resolve()
    output = Path(output).resolve()
    run = output.parent
    model = json.loads(safe(imported, 'design-model.json').read_text())
    blueprint = {'schemaVersion': '1.0', 'screens': {}, 'fonts': {}, 'assets': {}}

    def preserve(relative):
        src = safe(imported / 'evidence', relative)
        dst = run / 'design-evidence' / relative
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() and checksum(dst) != checksum(src):
            raise ValueError('Existing evidence differs; use a new import/run: ' + str(relative))
        if not dst.exists():
            shutil.copyfile(src, dst)
        return {'path': dst.relative_to(run).as_posix(), 'sha256': checksum(dst)}

    for screen in model['screens']:
        key = screen['figmaNodeId'].replace(':', '-')
        source = preserve('views/' + key + '.json')
        reference = preserve('views/' + key + '.png')
        raw = json.loads((run / source['path']).read_text())
        tree = raw['tree']; origin = tree['box']
        if raw['nodeId'] != screen['figmaNodeId']:
            raise ValueError('Design node identity differs')
        with Image.open(run / reference['path']) as image:
            dimensions = list(image.size)
        entry = {'nodeId': raw['nodeId'], 'source': source, 'reference': reference,
                 'referenceDimensions': dimensions, 'designViewport': [origin['w'], origin['h']],
                 'nodes': [], 'unresolvedVisualProperties': []}

        def visit(node, parent=None, system=False):
            system = system or node.get('name') in ('Status bar', 'Home indicator')
            box = node.get('box')
            if not box:
                raise ValueError('Missing source geometry: ' + node['id'])
            item = {'id': node['id'], 'parentId': parent, 'name': node.get('name', ''),
                    'type': node['type'], 'systemChrome': system, 'sourceBox': box,
                    'frame': {'x': box['x']-origin['x'], 'y': box['y']-origin['y'], 'w': box['w'], 'h': box['h']},
                    'layout': node.get('layout', {}),
                    'appearance': {k:node[k] for k in ('fills','color','strokes','effects','cornerRadius','opacity') if k in node}}
            if 'text' in node:
                item['copy'] = node['text']
                item['typography'] = node.get('font', {})
                font = {k:node.get('font', {}).get(k) for k in ('family','style','weight')}
                fid = stable_id('FONT-', font); item['fontId'] = fid
                blueprint['fonts'].setdefault(fid, {**font, 'sourceNodes': [], 'status': 'requires-runtime-font-binding'})['sourceNodes'].append(node['id'])
            variants = node.get('assets') or ({'source':node['asset']} if node.get('asset') else {})
            if variants:
                aid = stable_id('ASSET-', variants); item['assetId'] = aid
                blueprint['assets'].setdefault(aid, {'variants': {scale:preserve(path) for scale,path in variants.items()}, 'sourceNodes': []})['sourceNodes'].append(node['id'])
            if 'scrim' in node.get('name','').lower() and not node.get('fills'):
                entry['unresolvedVisualProperties'].append({'nodeId':node['id'], 'property':'fill-or-opacity', 'reason':'Exporter supplied no scrim fill; a name alone cannot establish a gradient. Inspect reference and record a reviewed reconstruction.'})
            entry['nodes'].append(item)
            for child in node.get('children', []):
                visit(child, node['id'], system)
        visit(tree)
        blueprint['screens'][screen['id']] = entry
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(blueprint, indent=2, ensure_ascii=False) + '\n')
    return blueprint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--import-root', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    try:
        result = build(args.import_root, args.out)
        print(json.dumps({'screens':len(result['screens']), 'fonts':len(result['fonts']), 'assets':len(result['assets']), 'output':args.out}))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, str(exc)+'\n')


if __name__ == '__main__':
    main()
