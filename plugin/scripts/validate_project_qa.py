#!/usr/bin/env python3
"""Read-only validation of project QA plans, live data and case execution evidence."""
import argparse,json
from run_store import RunStore
from project_qa import plan,runtime,execution

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',required=True);p.add_argument('--stage',choices=('plan','data','unit','ui'),default='plan');a=p.parse_args();s=RunStore(a.run)
    try:
        if a.stage=='plan':plan(s)
        elif a.stage=='data':runtime(s)
        else:execution(s,a.stage)
        print(json.dumps({'status':'passed','stage':a.stage,'limitation':'Runtime evidence is host-attested; plan checks alone do not prove executed APIs/tests'}));return 0
    except (ValueError,OSError,KeyError,TypeError) as e:print(json.dumps({'status':'blocked','reason':str(e)}));return 2
    finally:s.close()
if __name__=='__main__':raise SystemExit(main())
