"""Leaf-level source-to-requirement/story/test coverage, independent of app domain."""
import argparse,json
from pathlib import Path
from validate_artifacts import load
from fidelity_contract import file_hash


def required_nodes(screen):
    return {n['id']:n for n in screen['nodes'] if not n['systemChrome'] and
            ('copy' in n or 'assetId' in n or n.get('appearance'))}


def validate(store):
    blueprint=load(store.safe_path('design-blueprint.json'))
    specs=load(store.safe_path('screen-specifications.json'))
    stories=load(store.safe_path('jira-story-details.json'))
    reqs=load(store.safe_path('requirements.json'))['requirements']
    trace=load(store.safe_path('design-trace.json'))
    inputs=('design-blueprint.json','requirements.json','screen-specifications.json','jira-story-details.json','qa-data-plan.json')
    if trace.get('inputHashes')!={n:file_hash(store.safe_path(n)) for n in inputs}:
        raise ValueError('Design element trace inputs are stale')
    if set(trace.get('screens',{}))!=set(blueprint['screens']):
        raise ValueError('Design element trace must cover all screens')
    requirements={q['id']:q for q in reqs}
    for sid,screen in blueprint['screens'].items():
        nodes=required_nodes(screen);entries=trace['screens'][sid]
        if set(entries)!=set(nodes):raise ValueError('Missing/unknown source elements in design trace: '+sid)
        components={c['id'] for c in specs[sid]['components']}
        criteria={c['id']:c for c in specs[sid]['acceptanceCriteria']}
        for nid,entry in entries.items():
            if entry.get('status')!='specified':raise ValueError('Unresolved source element: '+nid)
            if entry.get('componentId') not in components:raise ValueError('Element component mismatch: '+nid)
            if not entry.get('requirementIds') or any(q not in requirements or sid not in requirements[q].get('screens',[]) for q in entry['requirementIds']):
                raise ValueError('Element requirement linkage mismatch: '+nid)
            acs=entry.get('acceptanceCriteriaIds',[])
            if not acs or any(a not in criteria or entry['componentId'] not in criteria[a]['componentIds'] for a in acs):
                raise ValueError('Element acceptance linkage mismatch: '+nid)
            linked={p:d for p,d in stories.items() if sid in d['screenIds'] and set(entry['requirementIds']).issubset(d['requirementIds'])}
            if not entry.get('storyIds') or not set(entry['storyIds']).issubset(linked):raise ValueError('Element Jira linkage mismatch: '+nid)
            cases={c['caseId']:c for p in entry['storyIds'] for c in linked[p]['testSubtasks']['ui']}
            ids=entry.get('uiCaseIds',[])
            if not ids or any(cid not in cases or sid not in cases[cid].get('screenIds',[]) or entry['componentId'] not in cases[cid].get('componentIds',[]) or not set(acs).issubset(cases[cid].get('acceptanceCriteriaIds',[])) for cid in ids):
                raise ValueError('Element UI case linkage mismatch: '+nid)
            # Exact source properties belong in rendered-node checks, never guessed SRS values.
            expected={k:nodes[nid][k] for k in ('copy','typography','frame','appearance','assetId') if k in nodes[nid]}
            if entry.get('sourceProperties')!=expected:raise ValueError('Element properties differ from design: '+nid)
            if entry.get('contentKind')=='dynamic':
                binding=entry.get('binding')
                fields=('endpointId','pointer','recordId','field')
                plans=load(store.safe_path('qa-data-plan.json')).get('screens',{}).get(sid,{}).get('fieldBindings',[])
                if not isinstance(binding,dict) or any(k not in binding for k in fields) or not any(b.get('nodeId')==nid and all(b.get(k)==binding[k] for k in fields) for b in plans):
                    raise ValueError('Dynamic source element must match approved QA API field binding: '+nid)
            elif entry.get('contentKind') not in ('static','decorative') or not isinstance(entry.get('binding'),str) or not entry['binding'].strip():
                raise ValueError('Element content/data binding decision missing: '+nid)
    return trace


def draft(store):
    inputs=('design-blueprint.json','requirements.json','screen-specifications.json','jira-story-details.json','qa-data-plan.json')
    blueprint=load(store.safe_path('design-blueprint.json'))
    return {'inputHashes':{n:file_hash(store.safe_path(n)) for n in inputs},'screens':{
        sid:{nid:{'status':'unresolved','componentId':'','requirementIds':[],'acceptanceCriteriaIds':[],
                  'storyIds':[],'uiCaseIds':[],'contentKind':'unknown','binding':'',
                  'sourceProperties':{k:node[k] for k in ('copy','typography','frame','appearance','assetId') if k in node}}
             for nid,node in required_nodes(screen).items()} for sid,screen in blueprint['screens'].items()}}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--run',required=True)
    parser.add_argument('--draft-out');args=parser.parse_args()
    class Store:
        def safe_path(self,name):return Path(args.run)/name
    try:
        if args.draft_out:
            path=Path(args.draft_out)
            if path.exists():raise ValueError('Preserve existing trace draft; choose another output')
            path.write_text(json.dumps(draft(Store()),indent=2)+'\n');print('Unresolved source-element draft written; resolve and review before approval')
        else:validate(Store());print('PASS: exact source-element trace coverage')
    except (ValueError,OSError,KeyError,TypeError) as error:parser.exit(1,str(error)+'\n')


if __name__=='__main__':raise SystemExit(main())
