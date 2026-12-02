#!/usr/bin/env python3
"""Prepare an existing host run without overwriting confirmed work/evidence."""
import argparse
from pathlib import Path
from adlc import atomic, compile_models
from render_srs import render
from validate_artifacts import load, validate_bundle

def prepare(directory):
    root=Path(directory)
    design=load(root/'design-model.json');requirements=load(root/'requirements.json');spec=load(root/'srs-model.json')
    bundle,_=compile_models(design,requirements)
    plan=root/'jira-plan.json';trace=root/'traceability.json'
    if plan.exists() != trace.exists():raise ValueError('Partial existing plan/traceability; reconcile before SRS preparation')
    if plan.exists():
        bundle['jira-plan']=load(plan);bundle['traceability']=load(trace)
        validate_bundle(bundle) # preserve existing keys, source/test/build evidence
    else:
        atomic(plan,bundle['jira-plan']);atomic(trace,bundle['traceability'])
    atomic(root/'SRS.md',render(design,requirements,spec))
    return root/'SRS.md'

def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args()
    try:print(prepare(a.run));return 0
    except (ValueError,OSError,TypeError,KeyError) as e:p.exit(1,f'ERROR: {e}\n')
if __name__=='__main__':raise SystemExit(main())
