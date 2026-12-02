"""Element-level visual observations; aggregate similarity is never production acceptance."""
import argparse
import json
import math
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter
from adlc import atomic
from flutter_adapter import sha
from flutter_design_readiness import inspect


def ink_observations(reference, actual, color):
    """Diagnostic geometry, not an OCR oracle or permission to shift render pixels."""
    if not isinstance(color, dict) or color.get('opacity', 1) != 1:
        return None
    value = color.get('hex', '').lstrip('#')
    if len(value) != 6:
        return None
    rgb = tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))
    masks = []
    for image in (reference, actual):
        mask = Image.new('L', image.size)
        mask.putdata([255 if max(abs(pixel[i] - rgb[i]) for i in range(3)) <= 70 else 0 for pixel in image.getdata()])
        masks.append(mask)
    def uncovered(first, second):
        total = sum(first.getdata())
        return sum(ImageChops.subtract(first, second.filter(ImageFilter.MaxFilter(3))).getdata()) / total if total else None
    return {'referenceInkBounds': masks[0].getbbox(), 'actualInkBounds': masks[1].getbbox(),
            'sourceColor': color['hex'], 'colorDistanceTolerance': 70, 'neighborhoodRadiusLogicalPixels': 1,
            'referenceInkOutsideActualNeighborhood': uncovered(masks[0], masks[1]),
            'actualInkOutsideReferenceNeighborhood': uncovered(masks[1], masks[0]),
            'limitation': 'Color-mask geometry only; matching background pixels can confound it. Raw pixel mismatch is retained, no pixels are moved, and acceptance still requires review.'}


def observe(import_root, screen_id, actual_path, logical_width, logical_height, tolerance=32, reference_background=None):
    if type(tolerance) is not int or not 0 <= tolerance <= 32:
        raise ValueError('Channel tolerance must be 0..32')
    root = Path(import_root).resolve()
    readiness = inspect(root, [screen_id])
    screen = readiness['screens'][0]
    viewport = screen['designViewport']
    if [logical_width, logical_height] != [viewport['w'], viewport['h']]:
        raise ValueError('Capture logical viewport differs from source; no automatic stretching/cropping')
    reference = root / 'evidence' / screen['reference']['path']
    actual_path = Path(actual_path).resolve()
    if actual_path == reference.resolve() or sha(actual_path) == sha(reference):
        raise ValueError('Reference copy cannot be actual render evidence')
    with Image.open(reference) as image:
        if reference_background is not None:
            import re
            if not isinstance(reference_background, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', reference_background):
                raise ValueError('Explicit reference background must be a six-digit color')
            image = Image.alpha_composite(Image.new('RGBA', image.size, reference_background), image.convert('RGBA'))
        expected = image.convert('RGB')
    with Image.open(actual_path) as image:
        actual = image.convert('RGB')
    sx, sy = actual.width / logical_width, actual.height / logical_height
    if sx != sy or sx not in (1, 2, 3, 4):
        raise ValueError('Capture must retain uniform, explicitly observed viewport density')
    rx, ry = expected.width / logical_width, expected.height / logical_height
    if rx != ry or rx not in (1, 2, 3, 4):
        raise ValueError('Reference must retain the design viewport at a uniform density')
    reference_pixels = list(expected.size)
    logical_size = (logical_width, logical_height)
    expected = expected.resize(logical_size, Image.Resampling.LANCZOS) if expected.size != logical_size else expected
    normalized = actual.resize(logical_size, Image.Resampling.LANCZOS) if actual.size != logical_size else actual
    if ImageChops.difference(normalized, expected).getbbox() is None:
        raise ValueError('Decoded reference copy cannot prove an actual app render')
    tree = json.loads((root / 'evidence' / screen['source']['path']).read_text())['tree']
    ox, oy = tree['box']['x'], tree['box']['y']
    nodes, unresolved = [], []
    def walk(node, system=False):
        system = system or node.get('name') in ('Status bar', 'Device gesture area', 'Home indicator')
        if not system and ('text' in node or node.get('asset') or node.get('assets')):
            b = node['box']
            box = [math.floor(b['x'] - ox), math.floor(b['y'] - oy),
                   math.ceil(b['x'] - ox + b['w']), math.ceil(b['y'] - oy + b['h'])]
            if box[0] < 0 or box[1] < 0 or box[2] > expected.width or box[3] > expected.height:
                raise ValueError('Node region escapes the full reference viewport')
            pixels = list(ImageChops.difference(normalized.crop(box), expected.crop(box)).getdata())
            if not pixels:
                raise ValueError('Empty source node visual region')
            entry = {'nodeId': node['id'], 'name': node.get('name'), 'kind': node['type'],
                     'referenceBox': box, 'mismatchFraction': sum(max(p) > tolerance for p in pixels) / len(pixels)}
            if 'text' in node:
                entry['inkDiagnostics'] = ink_observations(expected.crop(box), normalized.crop(box), node.get('color'))
            nodes.append(entry)
        if 'scrim' in node.get('name', '').lower() and not node.get('fills'):
            unresolved.append({'nodeId': node['id'], 'property': 'fill-or-opacity', 'reason': 'No exported fill; a node name alone does not establish a gradient'})
        for child in node.get('children', []):
            walk(child, system)
    walk(tree)
    return {'schemaVersion': '1.0', 'runtime': 'flutter', 'screenId': screen_id,
            'status': 'needs-review', 'productionReady': False, 'visualAcceptance': False,
            'actualSha256': sha(actual_path), 'referenceSha256': sha(reference),
            'logicalViewport': [logical_width, logical_height], 'actualPixels': list(actual.size),
            'referencePixels': reference_pixels, 'referenceDensity': rx,
            'observedDensity': sx, 'referenceBackground': reference_background, 'channelTolerance': tolerance, 'nodes': nodes,
            'unresolvedSourceProperties': unresolved,
            'limitation': 'Observations only. Source matching, registered capture provenance, approved per-element criteria and independent review are still required.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--import-root', required=True); p.add_argument('--screen-id', required=True)
    p.add_argument('--actual', required=True); p.add_argument('--logical-width', type=int, required=True)
    p.add_argument('--logical-height', type=int, required=True); p.add_argument('--out', required=True)
    a = p.parse_args()
    try:
        result = observe(a.import_root, a.screen_id, a.actual, a.logical_width, a.logical_height)
        atomic(a.out, result)
        print(json.dumps({'status': result['status'], 'nodes': len(result['nodes']), 'visualAcceptance': False}))
        return 2
    except (ValueError, OSError, KeyError, TypeError) as error:
        p.exit(1, str(error) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
