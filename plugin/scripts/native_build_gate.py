"""Existing native acceptance behind the runtime interface; receipt semantics unchanged."""
import hashlib
from pathlib import Path
from validate_artifacts import load, validate_schema


def validate(store):
    from run_store import digest
    receipt = load(store.safe_path('xcode-receipt.json'))
    validate_schema('xcode-receipt', receipt)
    source_hash = hashlib.sha256(''.join(digest(store.safe_path(n + '.json')) for n in ('implementation', 'unit-tests', 'ui-tests')).encode()).hexdigest()
    if receipt['sourceDigest'] != source_hash:
        raise ValueError('Build receipt does not match work manifests')
    if receipt['platform'] != 'Darwin' or receipt['status'] != 'passed':
        raise ValueError('Real macOS build and tests must pass')
    for item in receipt['commands']:
        if item['exitCode'] != 0 or not Path(item['log']).is_file() or digest(item['log']) != item['logSha256']:
            raise ValueError('Missing or failed command/log evidence')
    expected = {tid.removesuffix('()') for phase in ('unit-tests', 'ui-tests') for e in load(store.safe_path(phase + '.json'))['entries'] for tid in e['testIds']}
    if not expected or not expected.issubset(receipt['executedTestIds']):
        raise ValueError('Missing executed unit/UI test identifiers')
    if receipt['testsPassed'] <= 0 or receipt['testsFailed'] != 0:
        raise ValueError('Missing/failing executed tests')
    if not Path(receipt['resultBundle']).is_dir():
        raise ValueError('Missing xcresult bundle')
    from project_qa import enabled
    if enabled(store):
        from native_receipt import validate as validate_native
        validate_native(receipt, expected)
    return receipt
