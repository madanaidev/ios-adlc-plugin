#!/usr/bin/env python3
"""Extract exact source text as candidates; never silently create business records."""
import argparse,json
from run_store import RunStore
from fidelity_contract import validate_blueprint

def extract(store):
    blueprint,_,_=validate_blueprint(store)
    return {'status':'needs-classification','productionSeedAllowed':False,'candidates':[{'id':sid+'|'+n['id'],'screenId':sid,'nodeId':n['id'],'sourceText':n['copy'],'classification':'unclassified','sourceSha256':s['source']['sha256']} for sid,s in blueprint['screens'].items() for n in s['nodes'] if not n['systemChrome'] and n.get('copy')]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',required=True);p.add_argument('--out',required=True);a=p.parse_args();s=RunStore(a.run)
    try:
        value=extract(s);out=s.safe_path(a.out);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n');print(json.dumps({'status':value['status'],'candidates':len(value['candidates'])}))
    except (ValueError,OSError,KeyError,TypeError) as e:p.exit(1,str(e)+'\n')
    finally:s.close()
if __name__=='__main__':main()
