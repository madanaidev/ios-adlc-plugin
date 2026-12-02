"""Bind full imported-screen visual diagnostics to re-read native captures.

No score or user-authored threshold confers independent visual acceptance.
"""
import json
import math
import re
from pathlib import Path
from PIL import Image, ImageChops
from flutter_adapter import sha
from flutter_design_readiness import inspect
from flutter_native import verify
from flutter_visual_observe import observe


def audit(import_root, repository, receipt_file, bindings_file):
    native = verify(repository, receipt_file)
    receipt = json.loads(Path(receipt_file).read_text())
    report = inspect(import_root)
    screens = {s['screenId']: s for s in report['screens']}
    bindings = json.loads(Path(bindings_file).read_text())
    if (not isinstance(bindings, dict) or set(bindings) != {'schemaVersion', 'nativeReceiptSha256', 'screens'}
        or bindings['schemaVersion'] != '1.0' or bindings['nativeReceiptSha256'] != native['receiptSha256']
        or not isinstance(bindings['screens'], dict) or set(bindings['screens']) != set(screens)):
        raise ValueError('Every imported screen requires a current native receipt binding')
    used, results, gaps = set(), [], []
    root = Path(import_root).resolve()
    for sid, screen in screens.items():
        item = bindings['screens'][sid]
        required_fields = {'figmaNodeId', 'sourceSha256', 'referenceSha256', 'captureName', 'channelTolerance', 'maxMismatchFraction'}
        if not isinstance(item, dict) or set(item) not in (required_fields, required_fields | {'referenceComposite'}):
            raise ValueError('Exact visual screen binding fields required')
        if any(item.get(k) != value for k, value in (('figmaNodeId', screen['figmaNodeId']),
            ('sourceSha256', screen['source']['sha256']), ('referenceSha256', screen['reference']['sha256']))):
            raise ValueError('Stale visual source/reference binding: ' + sid)
        name = item['captureName']
        if name in used or name not in receipt['captures']: raise ValueError('Missing or aliased native screen capture')
        used.add(name); capture = receipt['captures'][name]
        tolerance, maximum = item['channelTolerance'], item['maxMismatchFraction']
        if type(tolerance) is not int or not 0 <= tolerance <= 32 or type(maximum) not in (int, float) or not math.isfinite(maximum) or not 0 <= maximum <= 1:
            raise ValueError('Explicit finite visual thresholds required (channel tolerance 0..32)')
        actual = Path(receipt_file).resolve().parent / capture['path']
        w, h = capture['logicalWidth'], capture['logicalHeight']
        if w != int(w) or h != int(h): raise ValueError('Integer logical viewport required for source-region comparison')
        reference = root / 'evidence' / screen['reference']['path']
        viewport = screen['designViewport']
        rw, rh = viewport['w'], viewport['h']
        if any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in (rw, rh)):
            raise ValueError('Invalid source reference viewport')
        with Image.open(reference) as image:
            if image.format != 'PNG' or image.width / rw != image.height / rh or image.width / rw not in (1, 2, 3, 4):
                raise ValueError('Reference raster must retain source viewport and uniform density')
            image.verify()
        tree = json.loads((root / 'evidence' / screen['source']['path']).read_text())['tree']
        background, composite = None, item.get('referenceComposite')
        if 'referenceComposite' in item:
            fills = tree.get('fills', [])
            if (not isinstance(composite, dict) or set(composite) != {'sourceNodeId', 'backgroundHex'}
                or composite['sourceNodeId'] != tree['id'] or not isinstance(composite['backgroundHex'], str)
                or not re.fullmatch(r'#[0-9a-fA-F]{6}', composite['backgroundHex'])
                or len(fills) != 1 or type(fills[0].get('opacity')) not in (int, float) or fills[0]['opacity'] != 1
                or str(fills[0].get('hex', '')).lower() != composite['backgroundHex'].lower()):
                raise ValueError('Diagnostic reference composite must match one opaque exported root fill')
            background = composite['backgroundHex']
        identity = {'screenId': sid, 'captureName': name, 'nativeCaseName': capture['caseName'],
            'actualSha256': capture['sha256'], 'sourceSha256': item['sourceSha256'], 'referenceSha256': item['referenceSha256'],
            'referenceViewport': [rw, rh], 'captureViewport': [w, h],
            'channelTolerance': tolerance, 'maxMismatchFraction': maximum,
            'referenceCompositing': {'method': 'source-root-solid-fill-diagnostic', **composite, 'approvedForAcceptance': False} if composite else None}
        if [w, h] != [rw, rh]:
            # A legitimate different-sized frame is an unresolved reference/state gap,
            # not permission to stretch, crop or discard other compatible screens.
            results.append({**identity, 'comparisonStatus': 'blocked-viewport', 'regions': [], 'observation': None})
            gaps.append({'screenId': sid, 'reason': 'Native viewport differs from full exported frame; explicit viewport/scroll-state reference required',
                         'referenceViewport': [rw, rh], 'captureViewport': [w, h]})
            continue
        with Image.open(reference) as image: reference_alpha = image.convert('RGBA').getchannel('A').getextrema()
        with Image.open(actual) as image: actual_alpha = image.convert('RGBA').getchannel('A').getextrema()
        if actual_alpha != (255, 255) or (reference_alpha != (255, 255) and background is None):
            results.append({**identity, 'comparisonStatus': 'blocked-transparency', 'regions': [], 'observation': None})
            gaps.append({'screenId': sid, 'reason': 'Transparent visual evidence requires an explicit source-bound diagnostic compositing contract; native captures must be opaque',
                         'referenceAlphaRange': list(reference_alpha), 'actualAlphaRange': list(actual_alpha)})
            continue
        observation = observe(root, sid, actual, int(w), int(h), tolerance, reference_background=background)
        with Image.open(reference) as image:
            if background is not None:
                image = Image.alpha_composite(Image.new('RGBA', image.size, background), image.convert('RGBA'))
            expected = image.convert('RGB').resize((int(w), int(h)), Image.Resampling.LANCZOS)
        with Image.open(actual) as image: rendered = image.convert('RGB').resize((int(w), int(h)), Image.Resampling.LANCZOS)
        # Enumerate every source node, including background, containers and tab bars.
        # Overlapping bounds are independent diagnostics; do not sum them as unique pixels.
        tree = json.loads((root / 'evidence' / screen['source']['path']).read_text())['tree']
        ox, oy = tree['box']['x'], tree['box']['y']; regions = []; seen = set()
        def walk(node):
            nid = node['id']
            if nid in seen: raise ValueError('Ambiguous visual node identity')
            seen.add(nid); b = node['box']
            box = [math.floor(b['x']-ox), math.floor(b['y']-oy), math.ceil(b['x']-ox+b['w']), math.ceil(b['y']-oy+b['h'])]
            if box[0] < 0 or box[1] < 0 or box[2] > w or box[3] > h or box[2] <= box[0] or box[3] <= box[1]:
                raise ValueError('Source visual region escapes viewport or is empty: ' + nid)
            pixels = list(ImageChops.difference(expected.crop(box), rendered.crop(box)).getdata())
            fraction = sum(max(p) > tolerance for p in pixels) / len(pixels)
            regions.append({'nodeId': nid, 'name': node.get('name'), 'box': box, 'mismatchFraction': fraction,
                            'thresholdExceeded': fraction > maximum})
            for child in node.get('children', []): walk(child)
        walk(tree)
        for region in regions:
            if region['thresholdExceeded']: gaps.append({'screenId': sid, 'nodeId': region['nodeId'], 'reason': 'Pixel mismatch exceeds configured threshold'})
        for unresolved in observation['unresolvedSourceProperties']: gaps.append({'screenId': sid, **unresolved})
        results.append({**identity, 'comparisonStatus': 'compared-needs-review', 'regions': regions, 'observation': observation})
    from validate_artifacts import validate_schema
    validate_schema('flutter-native-visual-bindings', bindings)
    return {'schemaVersion': '1.0', 'runtime': 'flutter',
        'status': 'visual-mismatch-or-source-gap' if gaps else 'needs-independent-visual-review',
        'nativeReceiptSha256': native['receiptSha256'], 'bindingsSha256': sha(bindings_file),
        'sourceArchiveSha256': report['sourceArchiveSha256'], 'screenCount': len(results), 'comparedScreenCount': sum(r['comparisonStatus'] == 'compared-needs-review' for r in results),
        'blockedScreenCount': sum(r['comparisonStatus'] != 'compared-needs-review' for r in results), 'screens': results, 'gaps': gaps,
        'visualAcceptance': False, 'lifecycleAcceptance': False, 'productionReady': False,
        'limitations': ['Registered local Flutter-view evidence, not CI attestation or system UI coverage',
            'Thresholds are authored diagnostic settings; permissive settings never imply approval',
            'All source-node bounds are compared without cropping, masks or alignment shifts; overlapping regions are not additive',
            'Semantic text, assets, interaction and responsive/accessibility correctness need independent review']}
