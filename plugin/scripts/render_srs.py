#!/usr/bin/env python3
"""Render engineering SRS sections from structured, validated specifications."""
import argparse
from adlc import atomic, compile_models
from validate_artifacts import load, validate_schema

def render(design,requirements,spec):
    compile_models(design,requirements);validate_schema('srs-model',spec)
    by_screen={s['id']:s for s in design['screens']}
    if {s['screenId'] for s in spec['screens']}!=set(by_screen):raise ValueError('Screen coverage mismatch')
    req_ids={q['id'] for q in requirements['requirements']}
    if {q for s in spec['screens'] for q in s['requirementIds']}!=req_ids:raise ValueError('Requirement coverage mismatch')
    _,base=compile_models(design,requirements)
    base=base.split('## Unspecified engineering contracts')[0]
    lines=[base,'## Engineering decisions','']+['- '+d for d in spec['decisions']]
    for screen in sorted(spec['screens'],key=lambda s:s['screenId']):
        lines+=['', '## '+screen['screenId']+' — '+by_screen[screen['screenId']]['name'],screen['purpose'],'Requirements: '+', '.join(screen['requirementIds'])]
        for key in ('layout','interactions','navigation','states','validation','accessibility','dataContracts','unitTestCases','uiTestCases'):
            lines+=['','### '+key,'']
            value=screen[key];lines+=['- '+v for v in value] if isinstance(value,list) else [value]
    lines+=['','## Remaining engineering questions','']+(['- '+q for q in spec['openQuestions']] or ['None recorded.'])
    return '\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('design','requirements','spec','out'):p.add_argument('--'+key,required=True)
    a=p.parse_args()
    try:atomic(a.out,render(load(a.design),load(a.requirements),load(a.spec)));return 0
    except (ValueError,OSError,KeyError,TypeError) as e:p.exit(1,f'ERROR: {e}\n')
if __name__=='__main__':raise SystemExit(main())
