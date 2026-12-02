#!/usr/bin/env python3
"""Check resource bindings or complete rendered-screen evidence without changing run state."""
import argparse
import json
from run_store import RunStore
from fidelity_contract import resource_bindings,visual_acceptance


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',required=True)
    parser.add_argument('--resources-only',action='store_true')
    args=parser.parse_args();store=RunStore(args.run)
    try:
        store.initialized()
        if args.resources_only:resource_bindings(store)
        else:visual_acceptance(store)
        print(json.dumps({'status':'passed','scope':'resource-bindings' if args.resources_only else 'render-evidence','limitation':'Runtime observations/capture provenance are host-attested; this does not establish production readiness'}))
        return 0
    except (ValueError,OSError,KeyError,TypeError) as exc:
        print(json.dumps({'status':'blocked','reason':str(exc)}));return 2
    finally:store.close()


if __name__=='__main__':raise SystemExit(main())
