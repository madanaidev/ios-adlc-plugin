#!/usr/bin/env python3
"""Run actual Xcode build/tests and bind receipts to source/test manifests."""
import argparse
import hashlib
import json
import platform
import subprocess
import uuid
from pathlib import Path
from adlc import atomic
from run_store import digest
from validate_artifacts import load, validate_schema

def execute(argv,cwd,log,timeout=1800):
    """No shell interpolation; preserve failure logs and use a bounded runtime."""
    log=Path(log);log.parent.mkdir(parents=True,exist_ok=True)
    with log.open('wb') as stream:
        try:
            result=subprocess.run(argv,cwd=cwd,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout,check=False)
            code=result.returncode
        except subprocess.TimeoutExpired:
            stream.write(b'\nADLC: command timed out\n');code=124
        except OSError:
            stream.write(b'\nADLC: executable unavailable\n');code=127
    return {'argv':argv,'exitCode':code,'log':str(log.resolve()),'logSha256':digest(log)}

def test_nodes(data):
    found={}
    def walk(value):
        if isinstance(value,dict):
            if value.get('nodeType')=='Test Case' and isinstance(value.get('nodeIdentifier'),str):
                found[value['nodeIdentifier'].removesuffix('()')]=value.get('result')
            for v in value.values():walk(v)
        elif isinstance(value,list):
            for v in value:walk(v)
    walk(data)
    return found

def run(run_dir,repository,project,scheme,destination,timeout=1800):
    if platform.system()!='Darwin': raise ValueError('Xcode execution requires macOS; no build/test pass recorded')
    root=Path(run_dir).resolve();repo=Path(repository).resolve();project=Path(project).resolve()
    if not project.is_relative_to(repo) or project.suffix not in ('.xcodeproj','.xcworkspace'):raise ValueError('Select a real project/workspace in the repository')
    if not project.exists():raise ValueError('Selected project/workspace is missing')
    if not scheme.strip() or not destination.strip():raise ValueError('Discover and supply a real scheme/destination')
    manifests=[load(root/(name+'.json')) for name in ('implementation','unit-tests','ui-tests')]
    for manifest in manifests:
        validate_schema('work-manifest',manifest)
        for entry in manifest['entries']:
            if Path(entry['path']).is_absolute() or '..' in Path(entry['path']).parts:raise ValueError('Use repository-relative source paths')
            source=(repo/entry['path']).resolve()
            if not source.is_relative_to(repo) or not source.is_file() or digest(source)!=entry['sha256']:raise ValueError('Source/test manifest is stale')
    from test_source_quality import validate_manifest
    for manifest in manifests[1:]:validate_manifest(repo,manifest)
    expected={tid.removesuffix('()') for m in manifests[1:] for e in m['entries'] for tid in e['testIds']}
    if not expected or any(not e['testIds'] for m in manifests[1:] for e in m['entries']):raise ValueError('Record actual expected XCTest/XCUITest node identifiers')
    source_hash=hashlib.sha256(''.join(digest(root/(n+'.json')) for n in ('implementation','unit-tests','ui-tests')).encode()).hexdigest()
    evidence=root/'evidence'/uuid.uuid4().hex;evidence.mkdir(parents=True)
    bundle=evidence/'tests.xcresult'
    base=['xcodebuild','-workspace' if project.suffix=='.xcworkspace' else '-project',str(project),'-scheme',scheme,'-destination',destination]
    commands=[execute(base+['build'],repo,evidence/'build.log',timeout)]
    if commands[0]['exitCode']!=0:raise ValueError('Build failed; see '+commands[0]['log'])
    commands.append(execute(base+['test','-resultBundlePath',str(bundle)],repo,evidence/'test.log',timeout))
    if commands[1]['exitCode']!=0 or not bundle.is_dir():raise ValueError('Tests failed or result bundle missing; see '+commands[1]['log'])
    commands.append(execute(['xcrun','xcresulttool','get','test-results','summary','--path',str(bundle)],repo,evidence/'summary.json',timeout))
    commands.append(execute(['xcrun','xcresulttool','get','test-results','tests','--path',str(bundle)],repo,evidence/'tests.json',timeout))
    if any(c['exitCode']!=0 for c in commands):raise ValueError('xcresult parsing command failed')
    summary=load(evidence/'summary.json');tree=load(evidence/'tests.json');found=test_nodes(tree)
    if not expected.issubset(found) or any(found[t]!='Passed' for t in expected):raise ValueError('Expected unit/UI tests did not all execute and pass; inspect xcresult test identifiers')
    passed=summary.get('passedTests');failed=summary.get('failedTests')
    if type(passed) is not int or type(failed) is not int or passed<=0 or failed!=0:raise ValueError('Unsupported or failing xcresult summary; no successful receipt written')
    after=hashlib.sha256(''.join(digest(root/(n+'.json')) for n in ('implementation','unit-tests','ui-tests')).encode()).hexdigest()
    if after!=source_hash:raise ValueError('Manifests changed during build/test')
    for m in manifests:
        for e in m['entries']:
            if digest(repo/e['path'])!=e['sha256']:raise ValueError('Source changed during build/test')
    receipt={'schemaVersion':'1.0','platform':'Darwin','status':'passed','sourceDigest':source_hash,
        'commands':commands,'resultBundle':str(bundle),'testsPassed':passed,'testsFailed':failed,
        'executedTestIds':sorted(found),'summary':summary}
    validate_schema('xcode-receipt',receipt);atomic(root/'xcode-receipt.json',receipt);return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',required=True);p.add_argument('--repository',required=True)
    p.add_argument('--project',required=True);p.add_argument('--scheme',required=True);p.add_argument('--destination',required=True);p.add_argument('--timeout',type=int,default=1800)
    a=p.parse_args()
    try: print(json.dumps(run(a.run,a.repository,a.project,a.scheme,a.destination,a.timeout),indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError) as e:p.exit(1,f'ERROR: {e}\n')
if __name__=='__main__':raise SystemExit(main())
