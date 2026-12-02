#!/usr/bin/env python3
"""Detect DTO key/type and catalog gaps from actual API samples; not a Swift compiler."""
import argparse,json,re,hashlib
from pathlib import Path


def bodies(source):
    result={}
    for match in re.finditer(r'\bstruct\s+(\w+)\s*[^{}]*\{',source):
        depth=1;end=match.end()
        while end<len(source) and depth:
            depth+=(source[end]=='{')-(source[end]=='}');end+=1
        if depth:raise ValueError('Unbalanced Swift model declaration')
        result[match.group(1)]=source[match.end():end-1]
    return result


def inspect(source,samples,assets=None):
    models=bodies(source);errors=[];unsupported=[];checked=0
    if not isinstance(samples,dict) or not samples:raise ValueError("Nonempty keyed API samples required")
    for name,records in samples.items():
        if name not in models:errors.append(name+': missing Swift model');continue
        body=models[name]
        if 'init(from' in body or 'init (from' in body:unsupported.append(name+': custom decoder requires native test');continue
        properties=re.findall(r'^\s*(?:public\s+)?(?:let|var)\s+(\w+)\s*:\s*([\w\[\]<>:?]+)(?:\s*=\s*[^\n{}]+)?\s*$',body,re.M)
        aliases={}
        for declaration in re.findall(r'\bcase\s+([^\n{}]+)',body):
            for item in declaration.split(','):
                match=re.fullmatch(r'\s*(\w+)(?:\s*=\s*"([^"]+)")?\s*',item)
                if match:aliases[match[1]]=match[2] or match[1]
        if not properties:unsupported.append(name+': no supported stored property declarations');continue
        records=records if isinstance(records,list) else [records]
        if not records:errors.append(name+': empty samples cannot establish decoding');continue
        for index,record in enumerate(records):
            if not isinstance(record,dict):errors.append(name+': sample must be object');continue
            checked+=1
            for field,typ in properties:
                key=aliases.get(field,field);optional=typ.endswith('?');kind=typ.rstrip('?')
                if key not in record or record[key] is None:
                    if not optional:errors.append(f'{name}[{index}].{field}: required JSON key {key} missing/null')
                    continue
                value=record[key];valid=True
                if kind=='String':valid=isinstance(value,str)
                elif kind in ('Int','Int64'):valid=type(value) is int
                elif kind in ('Double','Float','Decimal'):valid=type(value) in (int,float)
                elif kind=='Bool':valid=type(value) is bool
                elif kind.startswith('['):unsupported.append(name+'.'+field+': nested/array needs native decoder test')
                else:unsupported.append(name+'.'+field+': custom type needs native decoder test')
                if not valid:errors.append(f'{name}[{index}].{field}: wrong JSON type for {kind}')
            if assets:
                image=record.get('image_name',record.get('imageName'))
                if image is not None:
                    root = Path(assets).resolve()
                    catalog = (root/(str(image)+'.imageset')).resolve()
                    try:
                        if not isinstance(image, str) or not catalog.is_relative_to(root):raise ValueError('Invalid asset alias')
                        entries = json.loads((catalog/'Contents.json').read_text()).get('images', [])
                        filenames = [i['filename'] for i in entries if i.get('filename')]
                        if not filenames:raise ValueError('No bundled image files')
                        for filename in filenames:
                            path = (catalog/filename).resolve()
                            if not path.is_relative_to(catalog) or not path.is_file() or not path.stat().st_size:raise ValueError('Missing image bytes')
                    except (OSError, ValueError, TypeError, KeyError):
                        errors.append(name+': unresolved API image asset '+str(image))
    return {'status':'blocked' if errors or unsupported else 'static-contract-compatible','samplesChecked':checked,'errors':sorted(set(errors)),'nativeChecksRequired':sorted(set(unsupported)),'limitation':'Static supported DTO inspection only; run native JSONDecoder, runtime image/font lookup and real UI tests before acceptance'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--swift-models',required=True);p.add_argument('--samples',required=True);p.add_argument('--assets');p.add_argument('--out',required=True);a=p.parse_args()
    try:
        source=Path(a.swift_models);sample=Path(a.samples);report=inspect(source.read_text(),json.loads(sample.read_text()),a.assets)
        report['inputHashes']={source.name:hashlib.sha256(source.read_bytes()).hexdigest(),sample.name:hashlib.sha256(sample.read_bytes()).hexdigest()}
        output=Path(a.out);output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));return 2 if report['status']=='blocked' else 0
    except (ValueError,OSError,TypeError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
