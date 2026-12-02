#!/usr/bin/env python3
"""Stage exact exported images/colors/copy after approved implementation has started."""
import argparse
import json
import shutil
from pathlib import Path
from run_store import RunStore
from quality_policy import require_approval,profile
from fidelity_contract import validate_blueprint,file_hash


def write_exact(path, value):
    data=json.dumps(value,indent=2,ensure_ascii=False)+'\n'
    if path.exists() and path.read_text()!=data:raise ValueError('Existing resource differs; preserve/reconcile it explicitly: '+str(path))
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(data)


def stage(store, assets_directory, strings_path, source_language):
    if store.phase('implementation')['status']!='running':raise ValueError('Begin approved implementation before staging application resources')
    require_approval(store)
    blueprint,_,asset_ids=validate_blueprint(store)
    p=profile(store)
    if source_language not in p['languages']:raise ValueError('Source language differs from project profile')
    repo=Path(store.snapshot()['input']['repository']).resolve()
    def target(name):
        result=(repo/name).resolve()
        if Path(name).is_absolute() or not result.is_relative_to(repo):raise ValueError('Resource target must stay inside approved repository')
        return result
    assets=target(assets_directory);strings=target(strings_path)
    mapping={'assets':{},'colors':{},'strings':{}}
    for aid in sorted(asset_ids):
        name='figma_'+aid.lower().replace('-','_');folder=assets/(name+'.imageset');folder.mkdir(parents=True,exist_ok=True)
        images=[]
        for scale,entry in blueprint['assets'][aid]['variants'].items():
            source=store.safe_path(entry['path']);destination=folder/source.name
            if destination.exists() and file_hash(destination)!=entry['sha256']:raise ValueError('Existing asset differs')
            if not destination.exists():shutil.copyfile(source,destination)
            image={'idiom':'universal','filename':source.name}
            if scale in ('1x','2x','3x'):image['scale']=scale
            images.append(image)
        contents={'images':images,'info':{'version':1,'author':'ios-adlc-plugin'}}
        if any(i['filename'].endswith(('.svg','.pdf')) for i in images):contents['properties']={'preserves-vector-representation':True}
        write_exact(folder/'Contents.json',contents);mapping['assets'][aid]={'assetName':name,'catalog':str((folder/'Contents.json').relative_to(repo)),'requiresNativeLookup':True}
    catalog={'sourceLanguage':source_language,'strings':{},'version':'1.0'}
    for sid,screen in blueprint['screens'].items():
        for node in screen['nodes']:
            if node['systemChrome']:continue
            base='figma_'+sid.lower().replace('-','_')+'_'+node['id'].replace(':','_')
            colors=[]
            if node['appearance'].get('color'):colors.append(('text',node['appearance']['color']))
            colors.extend(('fill_'+str(i),v) for i,v in enumerate(node['appearance'].get('fills',[])) if v.get('hex'))
            for kind,color in colors:
                value=color['hex'].lstrip('#')
                if len(value)!=6:raise ValueError('Only explicit RGB source colors can be staged')
                name=base+'_'+kind;components={key:str(int(value[offset:offset+2],16)/255) for key,offset in (('red',0),('green',2),('blue',4))};components['alpha']=str(color.get('opacity',1))
                write_exact(assets/(name+'.colorset')/'Contents.json',{'colors':[{'idiom':'universal','color':{'color-space':'srgb','components':components}}],'info':{'version':1,'author':'ios-adlc-plugin'}})
                mapping['colors'][sid+'|'+node['id']+'|'+kind]=name
            if 'copy' in node:
                key=sid+'.'+node['id'];catalog['strings'][key]={'extractionState':'manual','localizations':{source_language:{'stringUnit':{'state':'translated','value':node['copy']}}}};mapping['strings'][sid+'|'+node['id']]=key
    write_exact(strings,catalog)
    # Staging is not target membership, runtime lookup, font resolution or rendering proof.
    return mapping


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--run',required=True);parser.add_argument('--assets-directory',required=True);parser.add_argument('--strings-path',required=True);parser.add_argument('--source-language',required=True);parser.add_argument('--out',required=True)
    args=parser.parse_args();store=RunStore(args.run)
    try:
        result=stage(store,args.assets_directory,args.strings_path,args.source_language)
        output=store.safe_path(args.out);output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');print(json.dumps({'status':'staged','mapping':args.out,'runtimeVerified':False}))
    except (ValueError,OSError,KeyError,TypeError) as exc:parser.exit(1,str(exc)+'\n')
    finally:store.close()


if __name__=='__main__':main()
