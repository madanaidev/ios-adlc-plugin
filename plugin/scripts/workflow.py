#!/usr/bin/env python3
"""Host-agent checkpoint CLI. Secrets and authentication stay in the host."""
import argparse
import json
from run_store import RunStore
from validate_artifacts import load

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',required=True,help='Run directory outside the installed plugin')
    sub=p.add_subparsers(dest='command',required=True)
    q=sub.add_parser('init');q.add_argument('url',nargs='?');q.add_argument('--export');q.add_argument('--repository',required=True)
    sub.add_parser('status');sub.add_parser('next')
    sub.add_parser('runtime-info')
    sub.add_parser('story-status')
    for command in ('story-begin','story-verify'):
        q=sub.add_parser(command);q.add_argument('story_id')
    q=sub.add_parser('story-deliver');q.add_argument('story_id');q.add_argument('--delivery',required=True)
    q=sub.add_parser('story-repair');q.add_argument('story_id');q.add_argument('--reason',required=True)
    sub.add_parser('memory');sub.add_parser('approval-status')
    q=sub.add_parser('memory-record');q.add_argument('--decision',required=True)
    sub.add_parser('quality-enable');sub.add_parser('document-digest');sub.add_parser('document-hashes')
    q=sub.add_parser('approve-documents');q.add_argument('--decision',required=True)
    q=sub.add_parser('approve-modules');q.add_argument('--decision',required=True)
    q=sub.add_parser('begin');q.add_argument('phase')
    q=sub.add_parser('finish');q.add_argument('phase');q.add_argument('--nonce',required=True);q.add_argument('--status',required=True);q.add_argument('--evidence',action='append',default=[]);q.add_argument('--issue',action='append',default=[])
    q=sub.add_parser('invalidate');q.add_argument('phase');q.add_argument('--reason',required=True)
    q=sub.add_parser('effect-prepare');q.add_argument('service');q.add_argument('target');q.add_argument('source_id');q.add_argument('--payload',required=True)
    q=sub.add_parser('effect-search');q.add_argument('marker');q.add_argument('--result',required=True)
    q=sub.add_parser('effect-dispatch');q.add_argument('marker');q.add_argument('--authorization',required=True)
    q=sub.add_parser('effect-confirm');q.add_argument('marker');q.add_argument('--receipt',required=True)
    q=sub.add_parser('effect-uncertain');q.add_argument('marker')
    a=p.parse_args();store=RunStore(a.run)
    try:
        if a.command=='init':
            if bool(a.url)==bool(a.export):raise ValueError('Initialize with either a Figma URL or --export <structured-design.zip>')
            from adlc import export_identity
            result=store.init(a.url or export_identity(a.export),a.repository)
            from quality_policy import enable
            enable(store,version=3)
            result['qualityPolicy']=3
        elif a.command=='runtime-info':
            from runtime_contract import for_store
            store.initialized()
            result=for_store(store).describe()
        elif a.command.startswith('story-'):
            import story_lifecycle as lifecycle
            if a.command=='story-status':result=lifecycle.status(store)
            elif a.command=='story-begin':result=lifecycle.begin(store,a.story_id)
            elif a.command=='story-verify':result=lifecycle.verify(store,a.story_id)
            elif a.command=='story-repair':result=lifecycle.repair(store,a.story_id,a.reason)
            else:result=lifecycle.deliver(store,a.story_id,load(a.delivery))
        elif a.command=='memory':
            from project_memory import snapshot
            result=snapshot(store)
        elif a.command=='memory-record':
            from project_memory import record
            result=record(store,load(a.decision))
        elif a.command=='approval-status':
            from quality_policy import approval_status
            result=approval_status(store)
        elif a.command=='quality-enable':
            from quality_policy import enable
            result=enable(store,version=3)
        elif a.command=='document-hashes':
            from quality_policy import document_hashes
            store.initialized()
            result={'documentHashes':document_hashes(store)}
        elif a.command=='document-digest':
            from quality_policy import documentation_digest
            result={'documentDigest':documentation_digest(store)}
        elif a.command in ('approve-documents','approve-modules'):
            from quality_policy import approve
            result=approve(store,load(a.decision))
        elif a.command=='status':result=store.snapshot()
        elif a.command=='next':result=store.next()
        elif a.command=='begin':result=store.begin(a.phase)
        elif a.command=='finish':result=store.finish(a.phase,a.nonce,a.status,a.evidence,a.issue)
        elif a.command=='invalidate':result=store.invalidate(a.phase,a.reason)
        elif a.command=='effect-prepare':result=store.prepare_effect(a.service,a.target,a.source_id,load(a.payload))
        elif a.command=='effect-search':
            data=load(a.result);result=store.search_result(a.marker,data['matches'],data['receipt'])
        elif a.command=='effect-dispatch':result=store.dispatch(a.marker,load(a.authorization))
        elif a.command=='effect-confirm':result=store.confirm(a.marker,load(a.receipt))
        else:result=store.uncertain(a.marker)
        print(json.dumps(result,indent=2));return 0
    except (ValueError,KeyError,TypeError,OSError) as e:p.exit(1,f'ERROR: {e}\n')
    finally:store.close()
if __name__=='__main__':raise SystemExit(main())
