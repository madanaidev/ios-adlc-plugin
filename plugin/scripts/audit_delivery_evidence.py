#!/usr/bin/env python3
"""Read-only audit of a generated run/project; missing checks never mean passed."""
import argparse,json
from pathlib import Path
from fidelity_contract import file_hash
from test_source_quality import inspect,methods,body_signature


def audit(run,repository,bundle=None):
    root=Path(run).resolve();repo=Path(repository).resolve();findings=[];sources={};visual=[]
    def safe(base,name):
        path=(base/name).resolve()
        if Path(name).is_absolute() or not path.is_relative_to(base):raise ValueError('Evidence path escapes its source root')
        return path
    def read(name):return json.loads(safe(root,name).read_text())
    expected=set()
    for kind in ('unit-tests','ui-tests'):
        try:
            manifest=read(kind+'.json')
            for e in manifest['entries']:
                path=safe(repo,e['path']);source=path.read_text();report=inspect(source,kind,e['testIds'])
                bodies=methods(source)
                sources[e['path']]={'kind':kind,'status':report['status'],'methods':len(bodies),'distinctBodies':len({body_signature(b) for b in bodies.values()}),'sourceHashCurrent':file_hash(path)==e['sha256']}
                if report['status']=='blocked' or not sources[e['path']]['sourceHashCurrent']:findings.append(kind+': source quality/hash failed: '+e['path'])
                expected.update(t.removesuffix('()') for t in e['testIds'])
        except (ValueError,OSError,KeyError,TypeError) as error:findings.append(kind+': '+str(error))
    try:
        for e in read('visual-report.json')['entries']:
            reference=safe(root,e['reference']['path']);actual=safe(root,e['actual']['path'])
            same=file_hash(reference)==file_hash(actual)
            visual.append({'screenId':e['screenId'],'sameReferenceBytes':same,'claimedStatus':e['status']})
            if same:findings.append(e['screenId']+': reference bytes substituted for actual capture')
    except (ValueError,OSError,KeyError,TypeError) as error:findings.append('visual evidence: '+str(error))
    native={'status':'not-run'}
    if bundle is not None:
        try:
            from native_receipt import observe
            summary,nodes=observe(bundle);receipt=read('xcode-receipt.json')
            native={'status':'observed','passedTests':summary.get('passedTests'),'actualTestIds':len(nodes),'actualUIIds':sum('UITests' in t for t in nodes),'claimedPassedTests':receipt.get('testsPassed'),'missingPlannedTestIds':sorted(expected-set(nodes))}
            if native['missingPlannedTestIds'] or receipt.get('testsPassed')!=summary.get('passedTests') or receipt.get('summary')!=summary or any(v!='Passed' for v in nodes.values()):
                findings.append('Native receipt/planned cases differ from actual xcresult')
        except (ValueError,OSError,KeyError,TypeError) as error:findings.append('native evidence: '+str(error))
    else:findings.append('Native xcresult not independently reread; supply --bundle')
    if not safe(root,'design-trace.json').is_file():findings.append('Missing source-element design trace')
    return {'status':'blocked' if findings else 'observed-checks-passed','productionReady':False,
            'findings':findings,'testSources':sources,'visual':visual,'native':native,
            'limitation':'Audit only. Passing these observations cannot qualify complete native functionality, design or live delivery.'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',required=True);p.add_argument('--repository',required=True);p.add_argument('--bundle');p.add_argument('--out',required=True);a=p.parse_args()
    try:
        report=audit(a.run,a.repository,a.bundle);Path(a.out).write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({'status':report['status'],'findings':len(report['findings']),'native':report['native'] if report['native']['status']=='not-run' else {k:v for k,v in report['native'].items() if k!='missingPlannedTestIds'}}));return 2 if report['status']=='blocked' else 0
    except (ValueError,OSError,KeyError,TypeError) as error:p.exit(1,str(error)+'\n')


if __name__=='__main__':raise SystemExit(main())
