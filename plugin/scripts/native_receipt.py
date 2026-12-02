"""Re-read the real xcresult bundle; never trust reported test totals/identifiers alone."""
import json
import platform
import subprocess
from pathlib import Path
from xcode_runner import test_nodes


def observe(bundle):
    if platform.system()!='Darwin':raise ValueError('Native receipt verification requires macOS xcresulttool')
    bundle=Path(bundle)
    if not bundle.is_dir() or bundle.suffix!='.xcresult':raise ValueError('Actual xcresult bundle required')
    data={}
    for kind in ('summary','tests'):
        result=subprocess.run(['xcrun','xcresulttool','get','test-results',kind,'--path',str(bundle)],capture_output=True,text=True,timeout=60)
        if result.returncode:raise ValueError('Native xcresult read failed: '+result.stderr.strip())
        data[kind]=json.loads(result.stdout)
    return data['summary'],test_nodes(data['tests'])


def validate(receipt,expected,bundle=None):
    summary,nodes=observe(bundle or receipt['resultBundle'])
    expected={t.removesuffix('()') for t in expected}
    if not expected or not expected.issubset(nodes) or any(nodes[t]!='Passed' for t in expected):
        raise ValueError('Real xcresult is missing or failing planned unit/UI tests')
    if receipt.get('testsPassed')!=summary.get('passedTests') or receipt.get('testsFailed')!=summary.get('failedTests') or receipt.get('summary')!=summary:
        raise ValueError('Reported native test counts/summary differ from actual xcresult')
    if set(receipt.get('executedTestIds',[]))!=set(nodes):raise ValueError('Reported executed tests differ from actual xcresult')
    if summary.get('failedTests')!=0 or summary.get('skippedTests',0)!=0 or any(v!='Passed' for v in nodes.values()):
        raise ValueError('Native result includes failed/skipped/unpassed tests')
    return summary,nodes
