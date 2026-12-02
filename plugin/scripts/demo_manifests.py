#!/usr/bin/env python3
import argparse
from pathlib import Path
from adlc import atomic
from run_store import digest
ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT/'examples/demo-ios-app'
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True);a=p.parse_args()
    cases={
      'implementation':[('App/DemoApp.swift',[]),('App/Counter.swift',[])],
      'unit-tests':[('Tests/CounterTests.swift',['DemoTests/CounterTests/testIncrement','DemoTests/CounterTests/testLimit','DemoTests/CounterTests/testReset'])],
      'ui-tests':[('UITests/HomeTests.swift',['DemoUITests/HomeTests/testActionAndReset'])]}
    out=Path(a.out)
    if out.exists() and any(out.iterdir()):raise SystemExit('Use an empty output directory')
    for kind,files in cases.items():
        atomic(out/(kind+'.json'),{'schemaVersion':'1.0','kind':kind,'entries':[
          {'path':path,'sha256':digest(REPO/path),'requirementIds':['FR-DEMO-001'],'testIds':ids} for path,ids in files]})
if __name__=='__main__':main()
