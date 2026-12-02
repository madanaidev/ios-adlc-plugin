"""Experimental source-bound iOS simulator integration runner and receipt re-reader."""
import json
import math
import os
import re
import shutil
import subprocess
import uuid
from pathlib import Path
from PIL import Image
from adlc import atomic
from flutter_adapter import probe, sdk_info, sha, source_snapshot
from process_runner import run_logged

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'templates/flutter/native_evidence'
DERIVED = {'ios/Flutter/Generated.xcconfig', 'ios/Flutter/flutter_export_environment.sh'}


def snapshot(repo):
    # These SDK-emitted files select the compiled entry point, including the nonce.
    # Their before/after hashes are retained separately, never treated as authored code.
    return {k:v for k,v in source_snapshot(repo).items() if k not in DERIVED}


def plan_cases(plan):
    if not isinstance(plan,dict) or plan.get('schemaVersion')!='1.0' or set(plan)!={'schemaVersion','cases'}:
        raise ValueError('Versioned native case/capture plan required')
    cases, captures = {}, set()
    if not isinstance(plan['cases'],list) or not plan['cases']: raise ValueError('Nonempty native cases required')
    import re
    for case in plan['cases']:
        if set(case)!={'name','captures'} or not isinstance(case['name'],str) or not case['name'].strip() or case['name'] in cases:
            raise ValueError('Unique native case names required')
        names=case['captures']
        if not isinstance(names,list) or not names or any(not isinstance(n,str) or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,79}',n) or n in captures for n in names) or len(names)!=len(set(names)):
            raise ValueError('Unique safe captures required for each native case')
        captures.update(names);cases[case['name']]=names
    return cases


def identity(flutter_probe, simulator_probe, device):
    if flutter_probe.get('exitCode')!=0 or simulator_probe.get('exitCode')!=0:
        raise ValueError('Native device discovery failed')
    devices=json.loads(flutter_probe['stdout']);simulators=json.loads(simulator_probe['stdout'])['devices']
    found=[d for d in devices if d.get('id')==device]
    observed=[(runtime,d) for runtime,items in simulators.items() for d in items if d.get('udid')==device]
    if len(found)!=1 or len(observed)!=1 or found[0].get('targetPlatform')!='ios' or found[0].get('emulator') is not True:
        raise ValueError('Select one explicit iOS simulator; host/Android/device substitutions rejected')
    runtime,sim=observed[0]
    if 'iOS-' not in runtime or sim.get('state')!='Booted' or sim.get('isAvailable') is not True:
        raise ValueError('Selected iOS simulator must already be available and booted')
    return {'id':device,'name':sim['name'],'runtime':runtime,'target':'ios','simulator':True}


def validate_result(directory, run_id, cases):
    if not isinstance(run_id,str) or not re.fullmatch(r'[a-f0-9]{32}',run_id): raise ValueError('Invalid native run ID')
    directory=Path(directory).resolve();path=directory/'driver-result.json'
    if not path.is_file() or path.is_symlink(): raise ValueError('Fresh driver result missing')
    result=json.loads(path.read_text());framework=result.get('framework',{})
    if result.get('schemaVersion')!='1.0' or result.get('runId')!=run_id or framework.get('runId')!=run_id or framework.get('schemaVersion')!='1.0' or result.get('visualAcceptance') is not False:
        raise ValueError('Missing/stale/scoped native run identity')
    statuses=framework.get('results')
    if not isinstance(statuses,dict) or set(statuses)!=set(cases) or any(v!='passed' for v in statuses.values()):
        raise ValueError('Native framework cases failed, missing or unexpected (grouped names unsupported)')
    expected={n:case for case,names in cases.items() for n in names}
    metadata=framework.get('captures');stored=result.get('storedCaptures')
    if not isinstance(metadata,dict) or set(metadata)!=set(expected) or not isinstance(stored,list) or len(stored)!=len(set(stored)) or set(stored)!=set(expected):
        raise ValueError('Native capture coverage differs from plan/framework/storage')
    actual={p.stem for p in directory.glob('*.png')}
    if actual!=set(expected): raise ValueError('Missing or unexpected native image files')
    captures={}
    for name,case in expected.items():
        item=metadata[name];image=directory/(name+'.png')
        if item.get('caseName')!=case or item.get('kind')!='flutter-view' or image.is_symlink():
            raise ValueError('Capture case/kind/path differs')
        values=[item.get(k) for k in ('physicalWidth','physicalHeight','pixelRatio','logicalWidth','logicalHeight')]
        if any(type(v) not in (float,int) or not math.isfinite(v) or v<=0 for v in values):
            raise ValueError('Invalid capture viewport/density')
        w,h,ratio,lw,lh=values
        if ratio not in (1,2,3,4) or w!=round(w) or h!=round(h) or not math.isclose(w/ratio,lw) or not math.isclose(h/ratio,lh):
            raise ValueError('Nonuniform/inconsistent native viewport')
        with Image.open(image) as png:
            if png.format!='PNG' or png.size!=(w,h): raise ValueError('Native PNG pixels differ from declared viewport')
            png.verify()
        captures[name]={'path':name+'.png','sha256':sha(image),**item}
    return {'driverResultSha256':sha(path),'cases':[{'name':n,'status':'passed','captures':cases[n]} for n in sorted(cases)],'captures':captures}


def _logged_probe(directory, name, argv):
    result=probe(argv);atomic(directory/name,result);return result


def run(repository, output, device, target, plan_file, flutter='flutter', timeout=1200):
    repo=Path(repository).resolve();output=Path(output).resolve()
    if output.is_relative_to(repo): raise ValueError('Native evidence must stay outside app sources')
    if type(timeout) is not int or not 1<=timeout<=3600: raise ValueError('Native timeout must be 1..3600 seconds')
    path=(repo/target).resolve()
    if Path(target).is_absolute() or not path.is_relative_to(repo/'integration_test') or not path.is_file() or not target.endswith('_test.dart'):
        raise ValueError('Select one explicit integration_test/*_test.dart target')
    cases=plan_cases(json.loads(Path(plan_file).read_text()))
    for name in ('adlc_driver.dart','adlc_evidence.dart'):
        project_file=repo/'test_driver'/name
        if not project_file.is_file() or sha(project_file)!=sha(TEMPLATES/name):
            raise ValueError('Stage the current unmodified native evidence templates in test_driver: '+name)
    if not (repo/'pubspec.lock').is_file(): raise ValueError('Resolve and lock Flutter integration_test dependencies first')
    executable=shutil.which(flutter)
    if not executable or not shutil.which('xcrun'): raise ValueError('Flutter and Xcode tools required')
    sdk=sdk_info(executable);before=snapshot(repo)
    run_id=uuid.uuid4().hex;directory=output/run_id;directory.mkdir(parents=True)
    atomic(directory/'plan.json',json.loads(Path(plan_file).read_text()))
    discovery=_logged_probe(directory,'devices-before.json',[executable,'devices','--machine'])
    sim=_logged_probe(directory,'simulator-before.json',['xcrun','simctl','list','devices','--json'])
    selected=identity(discovery,sim,device)
    derived_before={k:sha(repo/k) for k in DERIVED if (repo/k).is_file()}
    argv=[executable,'drive','--keep-app-running','--no-pub','--driver=test_driver/adlc_driver.dart',
          '--target='+target,'-d',device,'--dart-define=ADLC_RUN_ID='+run_id]
    env={**os.environ,'ADLC_NATIVE_OUTPUT':str(directory),'ADLC_NATIVE_RUN_ID':run_id}
    stdout,stderr=directory/'stdout.log',directory/'stderr.log'
    with stdout.open('wb') as out,stderr.open('wb') as err:
        code=run_logged(argv,cwd=repo,env=env,stdout=out,stderr=err,timeout=timeout)
    command={'argv':argv,'exitCode':code,'stdoutSha256':sha(stdout),'stderrSha256':sha(stderr)}
    atomic(directory/'command.json',command)
    if code!=0: raise ValueError('Native drive failed/timed out; evidence retained: '+str(directory))
    discovery_after=_logged_probe(directory,'devices-after.json',[executable,'devices','--machine'])
    sim_after=_logged_probe(directory,'simulator-after.json',['xcrun','simctl','list','devices','--json'])
    if identity(discovery_after,sim_after,device)!=selected: raise ValueError('Native device identity changed during run')
    if snapshot(repo)!=before: raise ValueError('Authored app/test/config sources changed during native execution')
    result=validate_result(directory,run_id,cases)
    receipt={'schemaVersion':'1.0','runtime':'flutter','scope':'experimental-ios-simulator-tests',
      'status':'passed','runId':run_id,'repository':str(repo),'target':target,'device':selected,'sdk':sdk,
      'sourceFiles':before,'derivedConfigBefore':derived_before,
      'derivedConfigAfter':{k:sha(repo/k) for k in DERIVED if (repo/k).is_file()},
      'planSha256':sha(directory/'plan.json'),'command':command,
      'probeHashes':{n:sha(directory/n) for n in ('devices-before.json','simulator-before.json','devices-after.json','simulator-after.json')},
      **result,'visualAcceptance':False,'coldRelaunchVerified':False,'backendVerified':False,
      'lifecycleAcceptance':False,'productionReady':False,
      'provenance':'Local SDK/framework output consistency; not trusted CI/provider attestation'}
    from validate_artifacts import validate_schema
    validate_schema('flutter-native-receipt',receipt)
    atomic(directory/'flutter-native-receipt.json',receipt)
    return {'receipt':str(directory/'flutter-native-receipt.json'),**receipt}


def verify(repository, receipt_file, *, recorded_repository=None):
    repo=Path(repository).resolve();path=Path(receipt_file).resolve();directory=path.parent
    if path.is_relative_to(repo): raise ValueError('Native receipt must be outside app sources')
    recorded=Path(recorded_repository).resolve() if recorded_repository is not None else repo
    receipt=json.loads(path.read_text())
    from validate_artifacts import validate_schema
    validate_schema('flutter-native-receipt',receipt)
    if (receipt.get('schemaVersion')!='1.0' or receipt.get('runtime')!='flutter'
        or receipt.get('scope')!='experimental-ios-simulator-tests' or receipt.get('status')!='passed'
        or Path(receipt.get('repository','')).resolve()!=recorded
        or any(receipt.get(k) is not False for k in ('visualAcceptance','coldRelaunchVerified','backendVerified','lifecycleAcceptance','productionReady'))):
        raise ValueError('Native receipt scope/acceptance differs')
    if snapshot(repo)!=receipt['sourceFiles']: raise ValueError('Native receipt stale for current authored sources')
    for name in ('adlc_driver.dart','adlc_evidence.dart'):
        if sha(repo/'test_driver'/name)!=sha(TEMPLATES/name): raise ValueError('Native evidence template changed')
    if sha(directory/'plan.json')!=receipt['planSha256']: raise ValueError('Native plan changed')
    command=json.loads((directory/'command.json').read_text())
    if command!=receipt['command'] or type(command.get('exitCode')) is not int or command['exitCode']!=0:
        raise ValueError('Native command missing/failed/changed')
    expected=['drive','--keep-app-running','--no-pub','--driver=test_driver/adlc_driver.dart',
              '--target='+receipt['target'],'-d',receipt['device']['id'],'--dart-define=ADLC_RUN_ID='+receipt['runId']]
    if command['argv'][1:]!=expected: raise ValueError('Native argv/device/target/nonce differs')
    for name in ('stdout','stderr'):
        if sha(directory/(name+'.log'))!=command[name+'Sha256']: raise ValueError('Native execution log changed')
    probes={}
    required=('devices-before.json','simulator-before.json','devices-after.json','simulator-after.json')
    if set(receipt['probeHashes'])!=set(required): raise ValueError('Device probe coverage incomplete')
    for name in required:
        if sha(directory/name)!=receipt['probeHashes'][name]: raise ValueError('Device probe changed')
        probes[name]=json.loads((directory/name).read_text())
    device=receipt['device']['id']
    if identity(probes[required[0]],probes[required[1]],device)!=receipt['device'] or identity(probes[required[2]],probes[required[3]],device)!=receipt['device']:
        raise ValueError('Recorded native identity differs')
    result=validate_result(directory,receipt['runId'],plan_cases(json.loads((directory/'plan.json').read_text())))
    if any(receipt.get(k)!=v for k,v in result.items()): raise ValueError('Native capture/result hashes changed')
    return {'status':'native-scenario-evidence-verified','scope':receipt['scope'],'caseCount':len(result['cases']),
      'captureCount':len(result['captures']),'receiptSha256':sha(path),'device':receipt['device'],
      'visualAcceptance':False,'coldRelaunchVerified':False,'backendVerified':False,'lifecycleAcceptance':False,'productionReady':False}
