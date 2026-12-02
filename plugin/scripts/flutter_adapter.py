"""Experimental Flutter host-test runner. Never issues device or lifecycle acceptance."""
import hashlib
import json
import os
import platform
import shutil
import subprocess
import uuid
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse
from adlc import atomic
from process_runner import run_logged

MAX_PROBE_OUTPUT = 1024 * 1024
MAX_TEST_EVENT_BYTES = 64 * 1024 * 1024
MAX_TEST_EVENT_LINE = 1024 * 1024
MAX_TEST_EVENT_LINES = 250000


def sha(path):
    digest=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()


def _event_lines(log):
    path=Path(log)
    if path.stat().st_size>MAX_TEST_EVENT_BYTES:
        raise ValueError('Test event stream exceeds byte limit')
    total=count=0
    with path.open('rb') as stream:
        while True:
            line=stream.readline(MAX_TEST_EVENT_LINE+1)
            if not line:break
            total+=len(line);count+=1
            if len(line)>MAX_TEST_EVENT_LINE:raise ValueError('Test event line exceeds byte limit')
            if total>MAX_TEST_EVENT_BYTES or count>MAX_TEST_EVENT_LINES:
                raise ValueError('Test event stream exceeds byte/line-count limit')
            try:yield line.decode('utf-8')
            except UnicodeDecodeError as error:raise ValueError('Test events must be UTF-8') from error


def probe(argv, timeout=60):
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        code=run_logged(argv,cwd=Path.cwd(),stdout=out,stderr=err,timeout=timeout)
        out.seek(0);err.seek(0)
        stdout,stderr=out.read(MAX_PROBE_OUTPUT+1),err.read(MAX_PROBE_OUTPUT+1)
    if len(stdout)>MAX_PROBE_OUTPUT or len(stderr)>MAX_PROBE_OUTPUT:
        return {'argv':argv,'exitCode':125,'stdout':'','stderr':'ProbeOutputLimitExceeded'}
    marker={124:'TimeoutExpired',127:'OSError'}.get(code,'')
    return {'argv':argv,'exitCode':code,'stdout':stdout.decode('utf-8',errors='replace'),
            'stderr':stderr.decode('utf-8',errors='replace') or marker}


def sdk_info(executable):
    result = probe([executable, '--version', '--machine'])
    try:
        info = json.loads(result['stdout'])
        if result['exitCode'] or not isinstance(info, dict) or not all(isinstance(info.get(k), str) and info[k].strip() for k in ('frameworkVersion', 'dartSdkVersion', 'frameworkRevision')):
            raise ValueError()
    except (ValueError, TypeError):
        raise ValueError('Flutter SDK version could not be verified')
    return info


def preflight(repository, targets=('android', 'ios'), flutter='flutter'):
    repo = Path(repository).resolve()
    if not targets or len(set(targets)) != len(targets) or set(targets) - {'android', 'ios'}:
        raise ValueError('Select unique Android/iOS targets')
    checks = []
    def add(name, passed, evidence):
        checks.append({'check': name, 'status': 'passed' if passed else 'blocked', 'evidence': evidence})
    add('flutter-project', (repo / 'pubspec.yaml').is_file() and (repo / 'lib').is_dir(), str(repo))
    executable = shutil.which(flutter)
    info = None
    if executable:
        try:
            info = sdk_info(executable)
            add('flutter-sdk', True, info)
        except ValueError as error:
            add('flutter-sdk', False, str(error))
    else:
        add('flutter-sdk', False, 'Flutter executable unavailable: ' + flutter)
    devices = []
    if info:
        result = probe([executable, 'devices', '--machine'])
        try:
            value = json.loads(result['stdout'])
            if result['exitCode'] or not isinstance(value, list) or any(not isinstance(d, dict) for d in value):
                raise ValueError()
            devices = value
            add('device-discovery', True, {'deviceIds': [d.get('id') for d in devices]})
        except (ValueError, TypeError):
            add('device-discovery', False, 'Flutter device enumeration failed')
    for target in targets:
        add(target + '-project', (repo / target).is_dir(), 'Project platform directory required')
        matching = [d.get('id') for d in devices if str(d.get('targetPlatform', '')).startswith(target) and d.get('isSupported') is True and d.get('id')]
        add(target + '-device', bool(matching), {'availableIds': matching})
        if target == 'ios':
            result = probe(['xcodebuild', '-version']) if platform.system() == 'Darwin' else None
            add('ios-xcode', bool(result and result['exitCode'] == 0), result['stdout'].strip() if result else 'A macOS/Xcode worker is required')
        if target == 'android':
            adb = shutil.which('adb')
            add('android-adb', bool(adb), adb or 'Android SDK platform-tools unavailable on PATH')
    return {'schemaVersion': '1.0', 'runtime': 'flutter', 'checkedAt': datetime.now(timezone.utc).isoformat(),
            'repository': str(repo), 'targets': list(targets), 'checks': checks,
            'status': 'ready-for-trial' if all(c['status'] == 'passed' for c in checks) else 'blocked',
            'productionReady': False, 'limitation': 'Availability only; doctor, licenses, builds, device tests and captures still require execution'}


def source_snapshot(repository):
    """Track all project inputs, including custom asset roots; prune generated output."""
    repo = Path(repository).resolve()
    selected = []
    ignored = {'.git', 'build', '.dart_tool', '.gradle', 'Pods', '.symlinks', 'ephemeral', '.idea'}
    for directory, folders, files in os.walk(repo, followlinks=False):
        folders[:] = sorted(n for n in folders if n not in ignored)
        for name in folders:
            if (Path(directory) / name).is_symlink():
                raise ValueError('Source roots must not be symlinks')
        selected.extend(Path(directory) / n for n in sorted(files) if n != '.DS_Store')
    files = {}
    for path in selected:
        if path.is_symlink():
            raise ValueError('Source symlinks require explicit asset staging: ' + str(path))
        if path.is_file():
            files[str(path.relative_to(repo))] = sha(path)
    if not (repo / 'pubspec.yaml').is_file() or not any(p.startswith('lib/') and p.endswith('.dart') for p in files):
        raise ValueError('A Flutter project with pubspec.yaml and lib Dart sources is required')
    return files


def parse_test_events(log, repository, expected, *, recorded_repository=None):
    """Fail closed on errors, skips, partial streams and zero real tests, including hidden failures."""
    repo = Path(repository).resolve()
    recorded = Path(recorded_repository).resolve() if recorded_repository is not None else repo
    if (not isinstance(expected,(list,tuple)) or not expected
            or any(not isinstance(x,str) or not x for x in expected) or len(set(expected))!=len(expected)):
        raise ValueError('Supply unique expected file::test-name identifiers')
    suites, tests, completed, results = {}, {}, set(), {}
    started = finished = False
    for line in _event_lines(log):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            # Flutter adds daemon-style process notifications to the Dart reporter.
            # They carry no test result and must never count as executed cases.
            if isinstance(event, list):
                if finished or not started or not event or any(
                    not isinstance(item, dict) or set(item) != {'event', 'params'}
                    or item['event'] != 'test.startedProcess'
                    or not isinstance(item['params'], dict)
                    or set(item['params']) != {'vmServiceUri'}
                    or item['params']['vmServiceUri'] is not None and not isinstance(item['params']['vmServiceUri'], str)
                    for item in event
                ):
                    raise ValueError('Unsupported Flutter process notification')
                continue
            kind = event['type']
        except (ValueError, TypeError, KeyError):
            raise ValueError('Invalid JSON test event stream')
        if finished:
            raise ValueError('Events after terminal test result')
        if kind == 'start':
            if started or not str(event.get('protocolVersion', '')).startswith('0.1.'):
                raise ValueError('Unsupported or repeated test protocol start')
            started = True
        elif not started:
            raise ValueError('Test protocol start is missing')
        elif kind == 'suite':
            suite = event['suite']
            if suite['id'] in suites:
                raise ValueError('Repeated test suite ID')
            suites[suite['id']] = suite
        elif kind == 'testStart':
            test = event['test']
            if test['id'] in tests:
                raise ValueError('Repeated test ID')
            tests[test['id']] = test
        elif kind == 'error':
            raise ValueError('Flutter test emitted an error, including a possible late error')
        elif kind == 'testDone':
            test_id = event['testID']
            if test_id not in tests or test_id in completed:
                raise ValueError('Unknown or repeated completed test')
            if event.get('result') != 'success' or event.get('skipped') is not False:
                raise ValueError('Failed or skipped Flutter test')
            if type(event.get('hidden')) is not bool:
                raise ValueError('Missing test visibility state')
            completed.add(test_id)
            if event['hidden']:
                continue
            test = tests[test_id]
            suite = suites.get(test['suiteID'])
            if not suite or not isinstance(test.get('name'), str) or not test['name'].strip():
                raise ValueError('Missing test suite/name')
            raw = suite['path']
            parsed = urlparse(raw)
            if parsed.scheme and (parsed.scheme != 'file' or parsed.netloc):
                raise ValueError('Unsupported test suite URI')
            path = Path(unquote(parsed.path) if parsed.scheme else raw)
            path = (recorded / path).resolve() if not path.is_absolute() else path.resolve()
            if not path.is_relative_to(recorded):
                raise ValueError('Recorded test suite escapes the original repository; test source must stay inside the project')
            path = (repo / path.relative_to(recorded)).resolve()
            if not path.is_relative_to(repo) or path.suffix != '.dart' or not path.is_file():
                raise ValueError('Test suite must be a Dart source inside the project')
            identifier = str(path.relative_to(repo)) + '::' + test['name']
            if identifier in results:
                raise ValueError('Ambiguous repeated file/test name')
            results[identifier] = 'passed'
        elif kind == 'done':
            if event.get('success') is not True:
                raise ValueError('Flutter test run did not succeed')
            finished = True
    if not finished or not results or set(tests) != completed or not set(expected).issubset(results):
        raise ValueError('Incomplete execution or missing planned Flutter tests')
    return [{'id': name, 'status': results[name]} for name in sorted(results)]


def run_host_tests(repository, output, test_paths, expected, flutter='flutter', timeout=600, capture_directory=None):
    repo = Path(repository).resolve()
    output = Path(output).resolve()
    if output.is_relative_to(repo):
        raise ValueError('Put experimental evidence outside the app repository')
    capture = Path(capture_directory).resolve() if capture_directory else None
    if capture and capture.is_relative_to(repo):
        raise ValueError('Host raster captures must stay outside the app repository')
    if type(timeout) is not int or not 1 <= timeout <= 3600:
        raise ValueError('Test timeout must be 1..3600 seconds')
    if not test_paths or len(set(test_paths)) != len(test_paths):
        raise ValueError('Select explicit, unique test files')
    for relative in test_paths:
        path = (repo / relative).resolve()
        if Path(relative).is_absolute() or not path.is_relative_to(repo / 'test') or not path.is_file() or not relative.endswith('_test.dart'):
            raise ValueError('Host-test runner accepts explicit test/*_test.dart files only')
    if not expected or len(set(expected)) != len(expected) or any(not isinstance(e, str) or '::' not in e or e.split('::', 1)[0] not in test_paths or not e.split('::', 1)[1].strip() for e in expected):
        raise ValueError('Expected IDs must bind selected test files to full test names')
    if {e.split('::',1)[0] for e in expected}!=set(test_paths):
        raise ValueError('Every selected test file requires an explicit expected case')
    if not (repo / 'pubspec.lock').is_file():
        raise ValueError('Resolve and lock Flutter dependencies before the trial')
    executable = shutil.which(flutter)
    if not executable:
        raise ValueError('Flutter executable unavailable; no successful receipt written')
    version = sdk_info(executable)
    before = source_snapshot(repo)
    evidence = output / uuid.uuid4().hex
    evidence.mkdir(parents=True)
    stdout, stderr = evidence / 'tests.jsonl', evidence / 'stderr.log'
    argv = [executable, 'test', '--no-pub', '--machine']
    if capture:
        argv.append('--dart-define=CAPTURE_DIR=' + str(capture))
    argv.extend(test_paths)
    with stdout.open('wb') as out, stderr.open('wb') as err:
        code = run_logged(argv, cwd=repo, stdout=out, stderr=err, timeout=timeout)
    command = {'argv': argv, 'exitCode': code, 'stdout': str(stdout), 'stdoutSha256': sha(stdout), 'stderr': str(stderr), 'stderrSha256': sha(stderr)}
    atomic(evidence / 'command.json', command)
    if code:
        raise ValueError('Flutter tests failed/unavailable; preserved logs: ' + str(evidence))
    tests = parse_test_events(stdout, repo, expected)
    if source_snapshot(repo) != before:
        raise ValueError('App/test/config sources changed during test execution')
    receipt = {'schemaVersion': '1.0', 'runtime': 'flutter', 'target': 'host', 'scope': 'experimental-host-tests',
               'status': 'passed', 'productionReady': False, 'lifecycleAcceptance': False,
               'repository': str(repo), 'sdk': version, 'sourceFiles': before,
               'expectedTestIds': sorted(expected), 'tests': tests, 'command': command}
    from validate_artifacts import validate_schema
    validate_schema('flutter-host-test-receipt', receipt)
    atomic(evidence / 'flutter-host-test-receipt.json', receipt)
    return {'receipt': str(evidence / 'flutter-host-test-receipt.json'), **receipt}
