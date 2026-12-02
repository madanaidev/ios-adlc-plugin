"""Early implementation fidelity gates using source-derived nodes and real capture evidence."""
import hashlib
import json
import math
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from validate_artifacts import load
from build_design_blueprint import stable_id

CHECKS = {'typography','colors','assets','copy','layout','alignment','clipping'}


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def flatten(node):
    result = {node['id']:node}
    for child in node.get('children',[]):
        result.update(flatten(child))
    return result


def validate_blueprint(store):
    from quality_policy import evidence_file
    blueprint = load(store.safe_path('design-blueprint.json'))
    design = load(store.safe_path('design-model.json'))
    expected = {s['id']:s for s in design['screens']}
    if set(blueprint.get('screens',{})) != set(expected):
        raise ValueError('Design blueprint screen coverage mismatch')
    used_fonts=set();used_assets=set()
    for sid, entry in blueprint['screens'].items():
        source=load(evidence_file(store,entry['source']))
        if source['nodeId'] != expected[sid]['figmaNodeId'] or entry['nodeId'] != source['nodeId']:
            raise ValueError('Blueprint source screen identity differs')
        reference=evidence_file(store,entry['reference'])
        with Image.open(reference) as image:
            if list(image.size)!=entry['referenceDimensions']:
                raise ValueError('Blueprint reference dimensions differ')
        tree=source['tree'];raw=flatten(tree);origin=tree['box']
        parents={}
        def record_parents(node,parent=None):
            parents[node['id']]=parent
            for child in node.get('children',[]):record_parents(child,node['id'])
        record_parents(tree)
        if entry.get('designViewport')!=[origin['w'],origin['h']]:raise ValueError('Blueprint design viewport differs')
        items=entry.get('nodes',[])
        if len(items)!=len(raw) or {n['id'] for n in items}!=set(raw):
            raise ValueError('Blueprint omits source descendants')
        system=set()
        for n in raw.values():
            if n.get('name') in ('Status bar','Home indicator'):system.update(flatten(n))
        for n in items:
            original=raw[n['id']];box=original['box']
            frame={'x':box['x']-origin['x'],'y':box['y']-origin['y'],'w':box['w'],'h':box['h']}
            appearance={k:original[k] for k in ('fills','color','strokes','effects','cornerRadius','opacity') if k in original}
            if n.get('parentId')!=parents[n['id']] or n.get('sourceBox')!=box or n.get('type')!=original['type'] or n.get('name')!=original.get('name','') or n['frame']!=frame or n['appearance']!=appearance or n['layout']!=original.get('layout',{}) or n.get('systemChrome')!=(n['id'] in system):
                raise ValueError('Blueprint differs from raw geometry/style: '+n['id'])
            if 'text' in original:
                if n.get('copy')!=original['text'] or n.get('typography')!=original.get('font',{}):
                    raise ValueError('Blueprint copy/font differs: '+n['id'])
                font={k:original.get('font',{}).get(k) for k in ('family','style','weight')}
                fid=stable_id('FONT-',font)
                if n.get('fontId')!=fid or any(blueprint['fonts'][fid].get(k)!=v for k,v in font.items()):
                    raise ValueError('Blueprint font mapping differs')
                if not n['systemChrome']:used_fonts.add(fid)
            variants=original.get('assets') or ({'source':original['asset']} if original.get('asset') else {})
            if variants:
                aid=stable_id('ASSET-',variants)
                if n.get('assetId')!=aid:raise ValueError('Blueprint asset mapping differs')
                entry_assets=blueprint['assets'][aid]['variants']
                if set(entry_assets)!=set(variants):raise ValueError('Blueprint asset variants missing')
                for scale,variant in entry_assets.items():
                    if variant['path']!='design-evidence/'+variants[scale]:raise ValueError('Blueprint asset source path differs')
                    evidence_file(store,variant)
                if not n['systemChrome']:used_assets.add(aid)
    return blueprint,used_fonts,used_assets



def font_matches(path, target):
    try:
        with TTFont(path) as font:
            names=font['name']
            family={n.toUnicode() for n in names.names if n.nameID in (1,16)}
            styles={n.toUnicode() for n in names.names if n.nameID in (2,17)}
            postscript={n.toUnicode() for n in names.names if n.nameID==6}
            normalize=lambda value: ''.join(c.lower() for c in value if c.isalnum())
            if target['family'] not in family or target['postScriptName'] not in postscript:return False
            if 'fvar' in font:
                axes={a.axisTag:a for a in font['fvar'].axes}
                selected=target.get('variationAxes',{})
                return selected.get('wght')==target['weight'] and all(k in axes and axes[k].minValue<=v<=axes[k].maxValue for k,v in selected.items())
            return normalize(target['style']) in {normalize(v) for v in styles} and font['OS/2'].usWeightClass==target['weight']
    except Exception as exc:
        raise ValueError('Invalid bundled font file: '+str(path)) from exc

def resource_bindings(store):
    from quality_policy import evidence_file
    blueprint,fonts,assets=validate_blueprint(store)
    bindings=load(store.safe_path('resource-bindings.json'))
    repo=store.snapshot()['input']['repository']
    if not fonts.issubset(bindings.get('fonts',{})) or not assets.issubset(bindings.get('assets',{})):
        raise ValueError('Missing exact font/asset resource bindings')
    for fid in fonts:
        target=bindings['fonts'][fid];wanted=blueprint['fonts'][fid]
        if target.get('status')!='verified' or target.get('fallbackUsed') is not False or not target.get('postScriptName'):
            raise ValueError('Unresolved/fallback font binding: '+fid)
        for key in ('family','style','weight'):
            if target.get(key)!=wanted[key]:raise ValueError('Font binding differs from design: '+fid)
        if not target.get('fontFiles') or not target.get('registrationFiles'):
            raise ValueError('Bundled font and registration evidence required')
        font_paths=[evidence_file(store,item,repo) for item in target['fontFiles']]
        if not any(font_matches(path,target) for path in font_paths):raise ValueError('Bundled font metadata differs from design/runtime binding')
        for item in target['registrationFiles']:evidence_file(store,item,repo)
        runtime=load(evidence_file(store,target['runtimeEvidence']))
        if runtime.get('postScriptName')!=target['postScriptName'] or runtime.get('resolved') is not True or runtime.get('fallbackUsed') is not False or any(runtime.get(k)!=target[k] for k in ('family','style','weight')) or runtime.get('variationAxes',{})!=target.get('variationAxes',{}):
            raise ValueError('Runtime font resolution missing/different')
    for aid in assets:
        target=bindings['assets'][aid]
        if target.get('status')!='verified' or not target.get('assetName'):
            raise ValueError('Asset catalog binding unresolved')
        source=blueprint['assets'][aid]['variants'].get(target.get('sourceVariant'))
        if not source:raise ValueError('Unknown source asset variant')
        installed=evidence_file(store,target['installedFile'],repo)
        if file_hash(installed)!=source['sha256']:
            conversion=target.get('conversion',{})
            if conversion.get('inputSha256')!=source['sha256'] or conversion.get('outputSha256')!=file_hash(installed) or not conversion.get('tool'):
                raise ValueError('Unverified asset replacement/conversion')
            evidence_file(store,conversion['evidence'])
        catalog=evidence_file(store,target['catalogContents'],repo)
        contents=load(catalog)
        declared=[catalog.parent/image['filename'] for image in contents.get('images',[]) if image.get('filename')]
        if not any(path.resolve()==installed.resolve() for path in declared):raise ValueError('Asset catalog does not reference verified installed file')
        runtime=load(evidence_file(store,target['runtimeEvidence']))
        if runtime.get('assetName')!=target['assetName'] or runtime.get('loaded') is not True:
            raise ValueError('Runtime asset lookup failed/unverified')
    return blueprint



def rendered_nodes(blueprint_screen, report, bindings, reference_kind, derived=None):
    required={n['id']:n for n in blueprint_screen['nodes'] if not n['systemChrome'] and ('copy' in n or 'assetId' in n or n['appearance'])}
    actual=report.get('renderedNodes',{})
    if set(actual)!=set(required):raise ValueError('Rendered node property coverage mismatch')
    overrides=(derived or {}).get('nodeOverrides',{})
    viewport=(derived or {}).get('viewportPoints',blueprint_screen['designViewport'])
    if report.get('viewportPoints')!=viewport:raise ValueError('Rendered logical viewport differs from reference contract')
    for nid,node in required.items():
        got=actual[nid];expected={**node,**overrides.get(nid,{})}
        for key,value in expected['frame'].items():
            measured=got.get('frame',{}).get(key)
            if type(measured) not in (int,float) or not math.isfinite(measured) or abs(measured-value)>1:raise ValueError('Rendered geometry differs: '+nid+'/'+key)
        if 'copy' in expected:
            if got.get('copy')!=expected['copy']:raise ValueError('Rendered copy differs: '+nid)
            wanted=expected['typography'];font=got.get('typography',{})
            for key in ('family','style','weight','align'):
                if str(font.get(key)).lower().replace(' ','')!=str(wanted.get(key)).lower().replace(' ',''):raise ValueError('Rendered font differs: '+nid+'/'+key)
            for key in ('size','letterSpacing','lineHeight'):
                value=wanted.get(key)
                if type(value) in (int,float):
                    measured=font.get(key)
                    if type(measured) not in (int,float) or not math.isfinite(measured) or abs(measured-value)>0.1:raise ValueError('Rendered typography differs: '+nid+'/'+key)
            binding=bindings['fonts'][node['fontId']]
            if got.get('postScriptName')!=binding['postScriptName'] or got.get('fallbackUsed') is not False:raise ValueError('Rendered font lookup/fallback differs')
        if 'assetId' in expected:
            if got.get('assetName')!=bindings['assets'][node['assetId']]['assetName']:raise ValueError('Rendered asset differs: '+nid)
        wanted=expected['appearance']
        if json.dumps(got.get('appearance'),sort_keys=True).lower()!=json.dumps(wanted,sort_keys=True).lower():raise ValueError('Rendered color/fill/corner style differs: '+nid)
    return True

def visual_acceptance(store,screen_ids=None):
    """Run before implementation completion and again at review."""
    from quality_policy import evidence_file, profile
    from visual_compare import compare,compare_scaled
    blueprint=resource_bindings(store)
    p=profile(store)
    expected={(s,t,l) for s in blueprint['screens'] for t in p['themeModes'] for l in p['languages']}
    visual=load(store.safe_path('visual-report.json'))
    audit=load(store.safe_path('render-audit.json'))
    if screen_ids is not None:
        if not screen_ids or not set(screen_ids).issubset(blueprint['screens']):raise ValueError('Unknown/empty story screen scope')
        expected={key for key in expected if key[0] in screen_ids}
        visual={'entries':[e for e in visual['entries'] if e['screenId'] in screen_ids]}
        audit=dict(audit,entries=[e for e in audit['entries'] if e['screenId'] in screen_ids])
    if audit.get('implementationDigest')!=file_hash(store.safe_path('implementation.json')):
        raise ValueError('Render audit differs from current implementation manifest')
    pairs={(e['screenId'],e['theme'],e['language']) for e in visual['entries']}
    audits={(e['screenId'],e['theme'],e['language']):e for e in audit['entries']}
    if pairs!=expected or len(pairs)!=len(visual['entries']) or set(audits)!=expected or len(audits)!=len(audit['entries']):
        raise ValueError('Rendered screen/theme/language coverage mismatch')
    specs=load(store.safe_path('screen-specifications.json'))
    criteria=load(store.safe_path('visual-criteria.json'))
    for e in visual['entries']:
        key=(e['screenId'],e['theme'],e['language'])
        reference=evidence_file(store,e['reference']);actual=evidence_file(store,e['actual']);evidence_file(store,e['diff'])
        if reference.resolve()==actual.resolve() or file_hash(reference)==file_hash(actual):
            raise ValueError('Reference image cannot substitute for real app capture')
        reference_kind=e.get('referenceKind')
        approved=blueprint['screens'][e['screenId']]['reference'] if reference_kind=='observed' else blueprint.get('approvedDerivedReferences',{}).get('|'.join(key)) if reference_kind=='approved-derived' else None
        if not approved or approved.get('sha256')!=file_hash(reference):raise ValueError('Reference is not bound to the approved blueprint')
        if reference_kind=='approved-derived' and (not approved.get('decisionSource') or approved!=specs[e['screenId']].get('derivedReferences',{}).get('|'.join(key))):raise ValueError('Derived reference must match approved screen specification')
        capture=load(evidence_file(store,e['captureEvidence']))
        if capture.get('platform')!='Darwin' or not capture.get('tool') or not capture.get('command') or not capture.get('bundleId') or capture.get('implementationDigest')!=audit['implementationDigest'] or capture.get('actualSha256')!=file_hash(actual):
            raise ValueError('Current real app capture evidence required')
        from project_qa import enabled as project_qa_enabled
        if project_qa_enabled(store):
            from capture_registry import validate as validate_capture
            validate_capture(store,capture,*key)
        tolerance=criteria['|'.join(key)]
        if type(tolerance.get('channelTolerance'))!=int or not 0<=tolerance['channelTolerance']<=32 or type(tolerance.get('maxMismatchFraction')) not in (int,float) or not 0<=tolerance['maxMismatchFraction']<=0.05:raise ValueError('Fidelity tolerance exceeds quality caps')
        density=e.get('density')
        if density is not None:
            if not isinstance(density,dict) or set(density)!={'viewportPoints','referenceScale','actualScale'}:
                raise ValueError('Explicit screenshot density metadata required')
            if density['viewportPoints']!=blueprint['screens'][e['screenId']]['designViewport'] or density['viewportPoints']!=audits[key].get('viewportPoints') or density['viewportPoints']!=capture.get('viewportPoints') or density['actualScale']!=capture.get('actualScale'):
                raise ValueError('Screenshot point viewport/scale differs from design, runtime or capture')
            measured=compare_scaled(reference,actual,tolerance['channelTolerance'],tolerance['maxMismatchFraction'],density['viewportPoints'],density['referenceScale'],density['actualScale'])
        else:
            measured=compare(reference,actual,tolerance['channelTolerance'],tolerance['maxMismatchFraction'])
        if measured['status']!='passed' or e.get('metrics')!=measured:
            raise ValueError('Visual measurements fail or differ from current images')
        if e.get('status')!='passed' or e.get('unresolvedDifferences')!=[] or not e.get('reviewer') or not e.get('device') or not e.get('viewport'):
            raise ValueError('Visual comparison unresolved')
        if e.get('referenceDimensions')!=measured.get('referenceDimensions',measured['dimensions']) or e.get('actualDimensions')!=measured.get('actualDimensions',measured['dimensions']):
            raise ValueError('Recorded visual dimensions differ from real images')
        components={c['id'] for c in specs[e['screenId']]['components']}
        record=audits[key]
        rendered_nodes(blueprint['screens'][e['screenId']],record,load(store.safe_path('resource-bindings.json')),reference_kind,approved if reference_kind=='approved-derived' else None)
        evidence_file(store,record['hierarchyEvidence'])
        checks=record.get('components',{})
        if set(checks)!=components:raise ValueError('Rendered component audit coverage mismatch')
        for cid,tests in checks.items():
            if set(tests)!=CHECKS:raise ValueError('Missing component fidelity checks: '+cid)
            for name,result in tests.items():
                if result.get('status')!='passed' or not isinstance(result.get('evidence'),str) or not result['evidence'].strip():
                    raise ValueError('Unresolved component fidelity: '+cid+'/'+name)
        if not record.get('reviewer') or record.get('unresolvedDifferences')!=[]:
            raise ValueError('Rendered component review unresolved')
    return True
