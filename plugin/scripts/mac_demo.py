#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from pathlib import Path
from xcode_runner import run
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True);a=p.parse_args()
    subprocess.run([sys.executable,str(ROOT/'scripts/demo_manifests.py'),'--out',a.out],check=True)
    result=subprocess.run(['xcrun','simctl','list','devices','available','--json'],check=True,capture_output=True,text=True)
    devices=json.loads(result.stdout)['devices']
    candidates=[d for runtime,items in devices.items() if 'iOS' in runtime for d in items if d.get('isAvailable') and 'iPhone' in d.get('name','')]
    if not candidates:raise SystemExit('No installed available iPhone simulator')
    chosen=sorted(candidates,key=lambda d:d['udid'])[0]
    repo=ROOT/'examples/demo-ios-app'
    run(a.out,repo,repo/'Demo.xcodeproj','Demo','platform=iOS Simulator,id='+chosen['udid'])
if __name__=='__main__':main()
