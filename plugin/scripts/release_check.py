#!/usr/bin/env python3
"""Fail closed: local test results never imply a live production release pass."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from run_store import RunStore
from adlc import atomic
ROOT=Path(__file__).resolve().parents[1]

def runtime_scope(runtimes=None):
    from runtime_contract import RUNTIMES, resolve
    selected=list(RUNTIMES) if runtimes is None else list(runtimes)
    if not selected or len(selected)!=len(set(selected)):
        raise ValueError('Select a nonempty unique release runtime scope')
    return [resolve(name) for name in selected]


def evaluate(live_run=None, runtimes=None):
    scope=runtime_scope(runtimes)
    checks=[]
    unavailable=[r.name for r in scope if not r.workflow_enabled]
    checks.append({'check':'release-runtime-workflow-support',
                   'status':'blocked' if unavailable else 'passed',
                   'evidence':{'runtimeScope':[r.name for r in scope],
                               'workflowsUnavailable':unavailable}})
    for name,argv in (
        ('plugin-and-schemas',[sys.executable,str(ROOT/'scripts/validate_plugin.py')]),
        ('example-contracts',[sys.executable,str(ROOT/'scripts/validate_artifacts.py')]),
        ('offline-regressions',[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_*.py'])):
        result=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=120)
        checks.append({'check':name,'status':'passed' if result.returncode==0 else 'failed','exitCode':result.returncode,'evidence':(result.stdout+result.stderr).strip()})
    from agent_evaluations import evaluate as evaluate_agents
    try:
        agent_report=evaluate_agents(ROOT/'evaluations/suite.json',ROOT/'evaluations/results')
        checks.append({'check':'historical-rc2-agent-output-evaluations','status':'passed' if agent_report['offlineQualityPassed'] else 'blocked','evidence':agent_report})
    except (OSError,ValueError,KeyError,TypeError) as e:
        checks.append({'check':'historical-rc2-agent-output-evaluations','status':'blocked','evidence':str(e)})
    checks.append({'check':'current-native-render-agent-evaluation','status':'blocked','evidence':'Current revision has source-contract and failing-image regressions; no successful real native repair/capture trial supplied. Historical draft-output trials do not certify current rendering.'})
    if live_run:
        store=RunStore(live_run)
        try:
            from quality_policy import policy
            from project_qa import enabled as project_qa_enabled
            if not policy(store) or not project_qa_enabled(store):raise ValueError('Current project QA quality policy must be enabled and audited before release')
            from runtime_contract import for_store
            live_runtime=for_store(store).name
            if {r.name for r in scope}!={live_runtime}:
                raise ValueError('A live lifecycle qualifies only its own runtime; supply separate qualification for every release runtime')
            if store.next()['status']!='complete':raise ValueError('Live lifecycle has unmet phase gates')
            for phase in store.snapshot()['phases']:store.gate(phase)
            receipt=json.loads(store.safe_path('host-install-receipt.json').read_text())
            if receipt.get('environment')!='live' or not receipt.get('hostVersion') or receipt.get('installed') is not True or receipt.get('skillInvoked') is not True:
                raise ValueError('Successful supported-host installation/invocation receipt missing')
            checks.append({'check':'live-end-to-end','status':'passed','evidence':store.snapshot()['runId']})
            for check in checks:
                if check['check']=='current-native-render-agent-evaluation':check.update(status='passed',evidence='Completed live lifecycle with enforced source-to-render gate: '+store.snapshot()['runId'])
        except (ValueError,OSError,KeyError,TypeError) as e:
            checks.append({'check':'live-end-to-end','status':'blocked','evidence':str(e)})
        finally:store.close()
    else:
        checks.append({'check':'live-end-to-end','status':'blocked','evidence':'No authenticated host/Figma/Jira/GitHub and real Mac/Xcode lifecycle supplied'})
    return {'version':(ROOT/'VERSION').read_text().strip(),
            'runtimeScope':[r.name for r in scope],
            'productionReady':all(c['status']=='passed' for c in checks),'checks':checks}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--live-run');p.add_argument('--out')
    from runtime_contract import RUNTIMES
    p.add_argument('--runtime',action='append',choices=RUNTIMES,help='Explicit release scope; default is every advertised runtime')
    a=p.parse_args()
    try:report=evaluate(a.live_run,a.runtime)
    except ValueError as error:p.exit(1,str(error)+'\n')
    if a.out:atomic(a.out,report)
    print(json.dumps(report,indent=2));return 0 if report['productionReady'] else 2
if __name__=='__main__':raise SystemExit(main())
