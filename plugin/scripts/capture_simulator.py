#!/usr/bin/env python3
"""Capture a running Mac simulator and compare without changing image geometry.
Navigate to the required state with XCUITest first. This helper does not prove
navigation, app freshness, semantic correctness or native test execution.
"""
import argparse
import hashlib
import json
import platform
import subprocess
from datetime import datetime,timezone
from pathlib import Path
from visual_compare import compare,compare_scaled


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def capture(device,bundle_id,implementation,reference,out,screen,state,theme,locale,tolerance,fraction,viewport_points=None,reference_scale=None,actual_scale=None):
    if platform.system()!='Darwin':raise ValueError('Real simulator capture requires macOS and Xcode')
    if not device or device=='booted':raise ValueError('Use an explicit simulator UDID; do not capture an ambiguous device')
    if not all((bundle_id,screen,state,theme,locale)):raise ValueError('Screen, state, theme, locale and bundle identity required')
    if not 0<=tolerance<=32 or not 0<=fraction<=0.05:raise ValueError('Comparison tolerance exceeds quality caps')
    impl_hash=sha(implementation);ref_hash=sha(reference)
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    command=['xcrun','simctl','io',device,'screenshot','--type=png',str(out/'actual.png')]
    # Query installed app identity; navigation is the preceding XCUITest's job.
    identity=subprocess.run(['xcrun','simctl','get_app_container',device,bundle_id,'app'],capture_output=True,text=True,timeout=30)
    (out/'app-identity.log').write_text(identity.stdout+identity.stderr)
    if identity.returncode:raise ValueError('Target app is not installed on selected simulator')
    result=subprocess.run(command,capture_output=True,text=True,timeout=60)
    (out/'capture.log').write_text(result.stdout+result.stderr)
    if result.returncode:raise ValueError('Simulator screenshot failed; inspect capture.log')
    evidence={'platform':'Darwin','tool':'xcrun simctl','command':command,'bundleId':bundle_id,'deviceUDID':device,'screenId':screen,'state':state,'theme':theme,'locale':locale,'capturedAt':datetime.now(timezone.utc).isoformat(),'implementationDigest':impl_hash,'actualSha256':sha(out/'actual.png'),'referenceSha256':ref_hash,'limitations':'Installed identity verified. Foreground state and current build must be verified by native test receipts and runtime audit.'}
    if viewport_points is not None:
        evidence.update(viewportPoints=viewport_points,actualScale=actual_scale)
    run_root=Path(implementation).resolve().parent
    if (run_root/'run.sqlite3').is_file():
        from run_store import RunStore
        from capture_registry import record
        if not out.resolve().is_relative_to(run_root):raise ValueError('Registered capture output must be inside the run')
        evidence.update({key:{'path':str((out/name).resolve().relative_to(run_root)),'sha256':sha(out/name)} for key,name in (('captureLog','capture.log'),('identityLog','app-identity.log'))})
        store=RunStore(run_root)
        try:evidence=record(store,evidence,out/'actual.png')
        finally:store.close()
    (out/'capture-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
    try:
        metrics=compare_scaled(reference,out/'actual.png',tolerance,fraction,viewport_points,reference_scale,actual_scale,out/'diff.png') if viewport_points is not None else compare(reference,out/'actual.png',tolerance,fraction,out/'diff.png')
    except ValueError as error:metrics={'status':'blocked','reason':str(error)}
    (out/'comparison.json').write_text(json.dumps(metrics,indent=2)+'\n')
    return metrics


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('device','bundle-id','implementation','reference','out','screen','state','theme','locale'):p.add_argument('--'+name,required=True)
    p.add_argument('--channel-tolerance',type=int,required=True);p.add_argument('--max-mismatch-fraction',type=float,required=True)
    p.add_argument('--viewport-points',nargs=2,type=int);p.add_argument('--reference-scale',type=int);p.add_argument('--actual-scale',type=int)
    a=p.parse_args()
    try:
        density=(a.viewport_points,a.reference_scale,a.actual_scale)
        if any(v is not None for v in density) and any(v is None for v in density):raise ValueError('All density options must be supplied together')
        result=capture(a.device,a.bundle_id,a.implementation,a.reference,a.out,a.screen,a.state,a.theme,a.locale,a.channel_tolerance,a.max_mismatch_fraction,*density)
        print(json.dumps(result,indent=2));return 0 if result['status']=='passed' else 2
    except (ValueError,OSError,subprocess.TimeoutExpired) as error:p.exit(1,str(error)+'\n')
if __name__=='__main__':raise SystemExit(main())
