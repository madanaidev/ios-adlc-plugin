"""Validate explicit visual candidates against immutable raw source/reference evidence."""
import math
from pathlib import Path
from flutter_design_readiness import inspect
from validate_artifacts import load


def validate(import_root, candidates):
    root = Path(import_root).resolve()
    report = inspect(root)
    screens = {s['screenId']: s for s in report['screens']}
    if not isinstance(candidates, list) or not candidates:
        raise ValueError('Explicit correction candidates required')
    result = {}
    for candidate in candidates:
        sid, nid = candidate['screenId'], candidate['nodeId']
        if sid not in screens or nid in result:
            raise ValueError('Unknown screen or duplicate corrected node')
        screen = screens[sid]
        if candidate.get('sourceSha256') != screen['source']['sha256'] or candidate.get('referenceSha256') != screen['reference']['sha256']:
            raise ValueError('Correction evidence is stale')
        raw = load(root / 'evidence' / screen['source']['path'])['tree']
        nodes = {}
        def walk(node):
            nodes[node['id']] = node
            for child in node.get('children', []): walk(child)
        walk(raw)
        node = nodes.get(nid)
        if not node or 'font' not in node or candidate.get('property') != 'font.letterSpacing':
            raise ValueError('Unsupported correction property/node')
        source = node['font'].get('letterSpacing', 0)
        value = candidate.get('value')
        if type(value) not in (float, int) or type(candidate.get('sourceValue')) not in (float, int) or not math.isfinite(value) or abs(value) > 10 or candidate.get('sourceValue') != source:
            raise ValueError('Invalid/stale source-value precondition')
        if candidate.get('status') != 'candidate-pending-review' or not isinstance(candidate.get('reason'), str) or not candidate['reason'].strip():
            raise ValueError('Candidate rationale/status required; do not fabricate approval')
        result[nid] = dict(candidate)
    return result


def validate_text_runs(import_root, candidates):
    """Bind missing mixed-size text reconstruction to raw text and both hashes."""
    root = Path(import_root).resolve()
    report = inspect(root)
    if not isinstance(candidates, dict): raise ValueError('Text-run candidates must be keyed by node ID')
    owners = {}
    for screen in report['screens']:
        def walk(node):
            owners.setdefault(node['id'], []).append((node, screen))
            for child in node.get('children', []): walk(child)
        walk(load(root / 'evidence' / screen['source']['path'])['tree'])
    for nid, candidate in candidates.items():
        if len(owners.get(nid, [])) != 1: raise ValueError('Unknown/ambiguous text node')
        node, screen = owners[nid][0]
        if candidate.get('sourceSha256') != screen['source']['sha256'] or candidate.get('referenceSha256') != screen['reference']['sha256']:
            raise ValueError('Stale text-run evidence')
        if 'text' not in node or node.get('font', {}).get('size') is not None or candidate.get('sourceText') != node['text']:
            raise ValueError('Only missing-size source text may be reconstructed')
        runs = candidate.get('runs')
        if not isinstance(runs, list) or not runs or any(not isinstance(r, dict) or not isinstance(r.get('text'), str) or type(r.get('size')) not in (int, float) or not math.isfinite(r['size']) or not 0 < r['size'] <= 200 for r in runs):
            raise ValueError('Invalid text-run sizes/content')
        if ''.join(r['text'] for r in runs) != node['text']:
            raise ValueError('Text runs alter source copy')
        if candidate.get('status') != 'candidate-pending-review' or not isinstance(candidate.get('reason'), str) or not candidate['reason'].strip():
            raise ValueError('Candidate rationale/status required')
    return candidates


def validate_asset_geometry(candidates, owners, manifest):
    """Allow only intrinsic raster geometry at declared density, never arbitrary warps."""
    if not isinstance(candidates, dict): raise ValueError('Asset geometry candidates must be keyed by node')
    for nid, candidate in candidates.items():
        if nid not in owners: raise ValueError('Unknown/ambiguous geometry node')
        node, source_hash, reference_hash = owners[nid]
        asset = node.get('asset')
        if node.get('type') != 'VECTOR' or asset not in manifest['assets']:
            raise ValueError('Geometry requires an exported vector asset')
        entry = manifest['assets'][asset]
        if candidate.get('asset') != asset or candidate.get('sourceSha256') != source_hash or candidate.get('referenceSha256') != reference_hash or candidate.get('assetSha256') != entry['sha256']:
            raise ValueError('Stale geometry evidence')
        if any(type(candidate.get(k)) not in (int, float) or not math.isfinite(candidate[k]) or candidate[k] < 0 or (k in ('width','height') and candidate[k] == 0) for k in ('width','height','sourceWidth','sourceHeight')):
            raise ValueError('Invalid geometry dimensions')
        if candidate['sourceWidth'] != node['box']['w'] or candidate['sourceHeight'] != node['box']['h']:
            raise ValueError('Stale source geometry')
        density = manifest.get('scale')
        if type(density) not in (int, float) or density not in (1,2,3,4) or any(not math.isclose(candidate[k], entry['dimensions'][i] / density, abs_tol=1e-9) for i,k in enumerate(('width','height'))):
            raise ValueError('Geometry must preserve intrinsic raster density')
        if candidate.get('policy') not in ('export-intrinsic-centered','export-intrinsic-top-left') or candidate.get('status') != 'candidate-pending-review' or not isinstance(candidate.get('reason'), str) or not candidate['reason'].strip():
            raise ValueError('Explicit geometry policy and pending-review rationale required')
    return candidates
