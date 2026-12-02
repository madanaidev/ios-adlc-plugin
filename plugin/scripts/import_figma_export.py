#!/usr/bin/env python3
"""Import a Baolv/figma-export ZIP as observed local ADLC design evidence."""
import argparse
import hashlib
import json
import re
import shutil
import stat
import tempfile
import unicodedata
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, BadZipFile
from adlc import parse_figma,parse_source,export_identity
from validate_artifacts import validate_schema

MAX_BYTES = 256 * 1024 * 1024
MAX_ARCHIVE_BYTES = MAX_BYTES + 64 * 1024 * 1024
MAX_NODES = 100000
MAX_DEPTH = 128


def member_name(info):
    name = info.filename
    raw = getattr(info, 'orig_filename', name)
    parts = name.rstrip('/').split('/')
    mode = stat.S_IFMT(info.external_attr >> 16)
    if (not name or len(name) > 1024 or '\x00' in raw or '\\' in name or ':' in name
            or name.startswith('/') or any(p in ('', '.', '..') for p in parts)
            or mode not in (0, stat.S_IFREG, stat.S_IFDIR)
            or mode == stat.S_IFDIR and not info.is_dir()
            or info.flag_bits & 1):
        raise ValueError('Unsafe ZIP path/type or encrypted member')
    return unicodedata.normalize('NFC', name.rstrip('/')).casefold()

def ident(prefix, node):
    return prefix + '-' + hashlib.sha256(node.encode()).hexdigest()[:16].upper()

def import_export(archive, output, url=None):
    if Path(archive).stat().st_size > MAX_ARCHIVE_BYTES:
        raise ValueError('Export archive exceeds compressed input limit')
    coordinates = parse_figma(url) if url else parse_source(export_identity(archive))
    url=coordinates['url']
    output = Path(output)
    if output.exists() or output.is_symlink():
        raise ValueError('Output already exists; import into a new evidence directory')
    with ZipFile(archive) as z:
        if len(z.infolist()) > 10000:
            raise ValueError('Export exceeds import limits')
        identities = set()
        for info in z.infolist():
            canonical = member_name(info)
            if canonical in identities:
                raise ValueError('Duplicate ZIP member or filesystem name collision')
            identities.add(canonical)
        entries = [i for i in z.infolist() if not i.is_dir()]
        if len(z.infolist()) > 10000 or sum(i.file_size for i in entries) > MAX_BYTES:
            raise ValueError('Export exceeds import limits')
        names = set()
        for i in entries:
            p = PurePosixPath(i.filename)
            if p.is_absolute() or '..' in p.parts or '\\' in i.filename or stat.S_ISLNK(i.external_attr >> 16):
                raise ValueError('Unsafe ZIP path')
            if i.filename in names:
                raise ValueError('Duplicate ZIP member')
            names.add(i.filename)
        roots = [n[:-len('meta.json')] for n in names if n.endswith('/meta.json') or n == 'meta.json']
        if len(roots) != 1:
            raise ValueError('Expected exactly one export meta.json; source-code ZIPs are not design exports')
        root = roots[0]
        required = [root + n + '.json' for n in ('meta','tokens','styles','components')]
        missing = sorted(set(required) - names)
        if missing:
            raise ValueError('Unsupported export layout; missing ' + ', '.join(missing) + '. Supply a structured export with node trees and screen references; image assets alone cannot specify an app.')
        def load(name):
            return json.loads(z.read(root + name))
        meta, tokens, styles, components = (load(n + '.json') for n in ('meta','tokens','styles','components'))
        if not all(isinstance(x, dict) for x in (meta,tokens,styles,components)):
            raise ValueError('Invalid export objects')
        views = [load(n[len(root):]) for n in sorted(names) if n.startswith(root+'views/') and n.endswith('.json')]
        if not views:
            raise ValueError('Export contains no views')
        warnings = ['Prototype flows, validation rules, backend contracts and runtime states are not provided by this exporter.']
        if coordinates.get('sourceKind')=='local-export':
            warnings.append('Export-only source uses immutable archive hash identity; no live Figma file identity has been verified.')
        elif meta.get('fileKey') != coordinates['fileKey']:
            warnings.append('Exporter fileKey differs from URL (often a file-name slug); confirm this export belongs to the supplied file. URL identity is retained.')
        if meta.get('scope') != 'file':
            warnings.append('Export scope is '+str(meta.get('scope'))+'; other pages may be absent.')
        counts = {'nodes':0,'assets':sum(n.startswith(root+'assets/') for n in names),'views':len(views)}
        colors, fonts, nodes, screen_ids = set(), set(), set(), set()
        def walk(node, refs, seen=None, depth=0):
            if seen is None: seen=set()
            if depth > MAX_DEPTH or counts['nodes'] >= MAX_NODES:
                raise ValueError('Export node tree exceeds depth/count limits')
            if not isinstance(node,dict) or not all(isinstance(node.get(k),str) and node[k] for k in ('id','name','type')):
                raise ValueError('Invalid node record')
            if node['id'] in seen:
                raise ValueError('Duplicate node identity within source tree: '+node['id'])
            seen.add(node['id'])
            nodes.add(node['id']); counts['nodes'] += 1
            if node.get('componentId'):
                if node['componentId'] not in components:
                    raise ValueError('Missing component definition: '+node['componentId'])
                refs.add(ident('CMP',node['componentId']))
            for path in [node.get('asset')] + list(node.get('assets',{}).values()):
                if path and root+path not in names:
                    raise ValueError('Missing referenced asset: '+path)
            for color in node.get('fills',[])+node.get('strokes',[])+[node.get('color',{})]:
                if color.get('hex'): colors.add(color['hex'])
            if node.get('font'): fonts.add(json.dumps(node['font'],sort_keys=True))
            children=node.get('children',[])
            if not isinstance(children,list): raise ValueError('Node children must be a list')
            for child in children: walk(child,refs,seen,depth+1)
        screens=[]
        for v in views:
            node=v['nodeId'];tree=v['tree']
            if tree['id'] != node or node in screen_ids: raise ValueError('Duplicate or inconsistent view ID')
            screen_ids.add(node);refs=set();walk(tree,refs)
            screens.append({'id':ident('SCR',node),'figmaNodeId':node,'name':tree['name'],'components':sorted(refs),'states':[], 'source':{'kind':'observed','figmaNodeId':node,'note':'Local export; raw layout in evidence/views; not live API verification'}})
        cmps=[]
        for key,c in sorted(components.items()):
            if c['id'] != key: raise ValueError('Inconsistent component ID')
            walk(c['tree'],set())
            cmps.append({'id':ident('CMP',key),'figmaNodeId':key,'name':c['name'],'source':{'kind':'observed','figmaNodeId':key}})
        if coordinates['nodeId'] is not None and coordinates['nodeId'] not in nodes:
            warnings.append('Requested URL node is absent from exported trees; import covers exported views, not verified URL scope.')
        model={'schemaVersion':'1.0','project':{'name':meta['fileName']},'figma':{'url':url,'fileKey':coordinates['fileKey']},'screens':screens,'components':cmps,'tokens':{'variables':tokens,'styles':styles,'observedColors':sorted(colors),'observedTypography':[json.loads(f) for f in sorted(fonts)]},'flows':[],'openQuestions':warnings}
        validate_schema('design-model',model)
        receipt={'sourceKind':'local_figma_export','archiveSha256':hashlib.sha256(Path(archive).read_bytes()).hexdigest(),'meta':meta,'counts':counts,'uniqueNodes':len(nodes),'warnings':warnings,'files':{n[len(root):]:hashlib.sha256(z.read(n)).hexdigest() for n in sorted(names) if n.startswith(root)}}
        output.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=output.parent) as temp:
            stage=Path(temp)/'import';stage.mkdir()
            for n in sorted(names):
                if not n.startswith(root): continue
                dest=stage/'evidence'/n[len(root):];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(n))
            for name,data in [('design-model',model),('import-receipt',receipt)]:
                (stage/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
            stage.rename(output)
    return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive');p.add_argument('--output',required=True);p.add_argument('--url');a=p.parse_args()
    try:
        r=import_export(a.archive,a.output,a.url);print(json.dumps({'output':a.output,'counts':r['counts'],'warnings':r['warnings']},indent=2))
    except (ValueError,KeyError,TypeError,OSError,RecursionError,BadZipFile,NotImplementedError) as e:p.exit(1,'ERROR: '+str(e)+'\n')
if __name__=='__main__': main()
