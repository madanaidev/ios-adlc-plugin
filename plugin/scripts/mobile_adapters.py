"""Experimental Android (Gradle/Kotlin) and React Native (Jest) host-test adapters.

These adapters follow the same fail-closed rules as the Flutter adapter:
explicit expected test IDs, no skipped/failed/missing cases, source hashes
before and after execution, logs kept outside the app repository, and
receipts that never claim device, lifecycle or production acceptance.
"""
import json
import os
import shutil
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree

from adlc import atomic
from flutter_adapter import probe, sha
from process_runner import run_logged

RUNTIMES = ('android', 'react-native')
MAX_REPORT_BYTES = 64 * 1024 * 1024
MAX_SOURCE_FILES = 50000
IGNORED_DIRS = {
    '.git', 'build', '.gradle', '.idea', '.cxx', '.externalNativeBuild', 'node_modules',
    'Pods', '.expo', '.expo-shared', 'DerivedData', '.dart_tool', '.symlinks', 'coverage',
    '.turbo', '.next', '.yarn', 'captures',
}
LOCKFILES = ('package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lockb', 'bun.lock')


def _now():
    return datetime.now(timezone.utc).isoformat()


def _check(checks, name, passed, evidence):
    checks.append({'check': name, 'status': 'passed' if passed else 'blocked', 'evidence': evidence})


def _gradle_files(repo):
    return [n for n in ('settings.gradle', 'settings.gradle.kts', 'build.gradle', 'build.gradle.kts') if (repo / n).is_file()]


def _package_json(repo):
    path = repo / 'package.json'
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text())
    except (ValueError, OSError):
        return None
    return data if isinstance(data, dict) else None


def _has_dependency(package, name):
    return any(isinstance(package.get(key), dict) and name in package[key]
               for key in ('dependencies', 'devDependencies', 'peerDependencies'))


def is_android_project(repo):
    return bool(_gradle_files(repo))


def is_react_native_project(repo):
    package = _package_json(repo)
    return bool(package and _has_dependency(package, 'react-native'))


def preflight(runtime, repository, targets=None):
    """Report tool/project availability only. Never builds, installs or runs tests."""
    if runtime not in RUNTIMES:
        raise ValueError('Unsupported experimental runtime: ' + str(runtime))
    repo = Path(repository).resolve()
    allowed = ('android',) if runtime == 'android' else ('android', 'ios')
    targets = tuple(targets or allowed)
    if len(set(targets)) != len(targets) or set(targets) - set(allowed):
        raise ValueError('Select unique targets from: ' + ', '.join(allowed))
    checks = []
    if runtime == 'android':
        _check(checks, 'android-project', is_android_project(repo), str(repo))
        android_root = repo
    else:
        package = _package_json(repo)
        _check(checks, 'react-native-project', bool(package and _has_dependency(package, 'react-native')), str(repo / 'package.json'))
        _check(checks, 'jest-configured', bool(package and (_has_dependency(package, 'jest') or 'jest' in package)), 'jest dependency or config in package.json')
        lock = [n for n in LOCKFILES if (repo / n).is_file()]
        _check(checks, 'dependency-lockfile', bool(lock), lock or 'Commit a package-manager lockfile')
        node = shutil.which('node')
        result = probe([node, '--version']) if node else None
        _check(checks, 'node', bool(result and result['exitCode'] == 0), result['stdout'].strip() if result else 'Node.js unavailable on PATH')
        _check(checks, 'node-modules', (repo / 'node_modules').is_dir(), 'Install dependencies before host tests')
        android_root = repo / 'android'
    if 'android' in targets:
        wrapper = android_root / 'gradlew'
        _check(checks, 'gradle-wrapper', wrapper.is_file() and os.access(wrapper, os.X_OK), str(wrapper))
        java = shutil.which('java')
        result = probe([java, '-version']) if java else None
        version = (result['stderr'] or result['stdout']).strip().splitlines()[:1] if result else []
        _check(checks, 'java', bool(result and result['exitCode'] == 0), version or 'JDK unavailable on PATH')
        sdk = os.environ.get('ANDROID_HOME') or os.environ.get('ANDROID_SDK_ROOT')
        _check(checks, 'android-sdk', bool(sdk and Path(sdk).is_dir()), sdk or 'Set ANDROID_HOME to the Android SDK')
        adb = shutil.which('adb')
        devices = []
        if adb:
            result = probe([adb, 'devices'])
            if result['exitCode'] == 0:
                devices = [line.split()[0] for line in result['stdout'].splitlines()[1:]
                           if len(line.split()) >= 2 and line.split()[1] == 'device']
        _check(checks, 'android-device', bool(devices), {'availableIds': devices} if adb else 'adb unavailable on PATH')
    if 'ios' in targets:
        _check(checks, 'ios-project', (repo / 'ios').is_dir(), str(repo / 'ios'))
        result = probe(['xcodebuild', '-version']) if shutil.which('xcodebuild') else None
        _check(checks, 'ios-xcode', bool(result and result['exitCode'] == 0), result['stdout'].strip() if result else 'A macOS/Xcode worker is required')
    return {'schemaVersion': '1.0', 'runtime': runtime, 'checkedAt': _now(), 'repository': str(repo),
            'targets': list(targets), 'checks': checks,
            'status': 'ready-for-trial' if all(c['status'] == 'passed' for c in checks) else 'blocked',
            'productionReady': False,
            'limitation': 'Availability only; builds, device tests and captures still require execution'}


def source_snapshot(repository, runtime):
    repo = Path(repository).resolve()
    if runtime == 'android' and not is_android_project(repo):
        raise ValueError('An Android Gradle project (settings.gradle[.kts] or build.gradle[.kts]) is required')
    if runtime == 'react-native' and not is_react_native_project(repo):
        raise ValueError('A React Native project with react-native in package.json is required')
    files = {}
    for directory, folders, names in os.walk(repo, followlinks=False):
        folders[:] = sorted(n for n in folders if n not in IGNORED_DIRS)
        for name in folders:
            if (Path(directory) / name).is_symlink():
                raise ValueError('Source directories must not be symlinks: ' + str(Path(directory) / name))
        for name in sorted(names):
            path = Path(directory) / name
            if name == '.DS_Store' or path.is_symlink() or not path.is_file():
                continue
            files[str(path.relative_to(repo))] = sha(path)
            if len(files) > MAX_SOURCE_FILES:
                raise ValueError('Project exceeds the source snapshot file limit')
    return files


def _bounded(path):
    if Path(path).stat().st_size > MAX_REPORT_BYTES:
        raise ValueError('Test report exceeds byte limit: ' + str(path))


def parse_junit_reports(paths, expected):
    """Parse JUnit XML (Gradle, Espresso, Detox, jest-junit). Fail on any non-pass."""
    _validate_expected(expected)
    if not paths:
        raise ValueError('No JUnit XML reports were produced by this execution')
    results = {}
    for path in sorted(paths, key=str):
        _bounded(path)
        try:
            root = ElementTree.parse(path).getroot()
        except ElementTree.ParseError as error:
            raise ValueError('Invalid JUnit XML: ' + str(path)) from error
        if root.tag not in ('testsuite', 'testsuites'):
            raise ValueError('Unsupported JUnit root element: ' + str(path))
        for case in root.iter('testcase'):
            name, classname = case.get('name'), case.get('classname')
            if not name or not classname:
                raise ValueError('JUnit testcase without classname/name: ' + str(path))
            if any(case.find(tag) is not None for tag in ('failure', 'error')):
                raise ValueError('Failed test: ' + classname + '::' + name)
            if case.find('skipped') is not None:
                raise ValueError('Skipped test is not executed evidence: ' + classname + '::' + name)
            identifier = classname + '::' + name
            if identifier in results:
                raise ValueError('Ambiguous repeated test identifier: ' + identifier)
            results[identifier] = 'passed'
    return _close(results, expected)


def parse_jest_report(path, repository, expected):
    """Parse `jest --json` output; reject failures, skips, todos and suite errors."""
    _validate_expected(expected)
    _bounded(path)
    repo = Path(repository).resolve()
    try:
        report = json.loads(Path(path).read_text())
    except ValueError as error:
        raise ValueError('Invalid Jest JSON report') from error
    if not isinstance(report, dict) or not isinstance(report.get('testResults'), list):
        raise ValueError('Unsupported Jest report shape')
    for key in ('numFailedTests', 'numPendingTests', 'numTodoTests', 'numRuntimeErrorTestSuites', 'numFailedTestSuites'):
        if report.get(key, 0):
            raise ValueError('Jest reported ' + key + '=' + str(report[key]))
    if report.get('success') is not True:
        raise ValueError('Jest run did not succeed')
    results = {}
    for suite in report['testResults']:
        if not isinstance(suite, dict) or suite.get('status') != 'passed':
            raise ValueError('Jest suite did not pass')
        suite_path = Path(str(suite.get('name', ''))).resolve()
        if not suite_path.is_relative_to(repo) or not suite_path.is_file():
            raise ValueError('Jest suite must be a source file inside the project')
        relative = str(suite_path.relative_to(repo))
        for case in suite.get('assertionResults', []):
            if not isinstance(case, dict) or not isinstance(case.get('fullName'), str) or not case['fullName'].strip():
                raise ValueError('Jest assertion without a full name')
            if case.get('status') != 'passed':
                raise ValueError('Non-passing Jest case (' + str(case.get('status')) + '): ' + case['fullName'])
            identifier = relative + '::' + case['fullName']
            if identifier in results:
                raise ValueError('Ambiguous repeated test identifier: ' + identifier)
            results[identifier] = 'passed'
    return _close(results, expected)


def _validate_expected(expected):
    if (not isinstance(expected, (list, tuple)) or not expected
            or any(not isinstance(x, str) or '::' not in x or not x.split('::', 1)[1].strip() for x in expected)
            or len(set(expected)) != len(expected)):
        raise ValueError('Supply unique expected <suite>::<test name> identifiers')


def _close(results, expected):
    if not results:
        raise ValueError('Zero executed tests')
    missing = sorted(set(expected) - set(results))
    if missing:
        raise ValueError('Planned tests missing from execution: ' + ', '.join(missing[:10]))
    return [{'id': name, 'status': results[name]} for name in sorted(results)]


def _prepare(repository, output, timeout, runtime):
    repo = Path(repository).resolve()
    output = Path(output).resolve()
    if output.is_relative_to(repo):
        raise ValueError('Put evidence outside the app repository')
    if type(timeout) is not int or not 1 <= timeout <= 3600:
        raise ValueError('Test timeout must be 1..3600 seconds')
    before = source_snapshot(repo, runtime)
    evidence = output / uuid.uuid4().hex
    evidence.mkdir(parents=True)
    return repo, evidence, before


def _execute(argv, cwd, evidence, timeout):
    stdout, stderr = evidence / 'stdout.log', evidence / 'stderr.log'
    with stdout.open('wb') as out, stderr.open('wb') as err:
        code = run_logged(argv, cwd=cwd, stdout=out, stderr=err, timeout=timeout)
    command = {'argv': argv, 'exitCode': code, 'stdout': str(stdout), 'stdoutSha256': sha(stdout),
               'stderr': str(stderr), 'stderrSha256': sha(stderr)}
    atomic(evidence / 'command.json', command)
    if code:
        raise ValueError('Test command failed/unavailable (exit ' + str(code) + '); preserved logs: ' + str(evidence))
    return command


def _receipt(runtime, kind, repo, before, expected, tests, command, reports, evidence):
    if source_snapshot(repo, runtime) != before:
        raise ValueError('App/test/config sources changed during test execution')
    receipt = {'schemaVersion': '1.0', 'runtime': runtime, 'target': 'host', 'testKind': kind,
               'scope': 'experimental-host-tests', 'status': 'passed', 'productionReady': False,
               'lifecycleAcceptance': False, 'repository': str(repo), 'executedAt': _now(),
               'sourceFiles': before, 'expectedTestIds': sorted(expected), 'tests': tests,
               'reports': reports, 'command': command}
    from validate_artifacts import validate_schema
    validate_schema('mobile-host-test-receipt', receipt)
    path = evidence / 'mobile-host-test-receipt.json'
    atomic(path, receipt)
    return {'receipt': str(path), **receipt}


def run_android_tests(repository, output, expected, task='testDebugUnitTest', module='app', timeout=1200):
    """Run one Gradle test task via the project wrapper and audit its fresh JUnit XML."""
    _validate_expected(expected)
    if not task or not task.replace('-', '').replace('_', '').isalnum():
        raise ValueError('Gradle task must be a plain task name')
    if not module or any(not p or not p.replace('-', '').replace('_', '').isalnum() for p in module.split(':')):
        raise ValueError('Module must be a Gradle project path such as app or feature:login')
    repo, evidence, before = _prepare(repository, output, timeout, 'android')
    wrapper = repo / 'gradlew'
    if not wrapper.is_file() or not os.access(wrapper, os.X_OK):
        raise ValueError('Executable Gradle wrapper (gradlew) is required at the project root')
    module_dir = repo.joinpath(*module.split(':'))
    if not module_dir.is_dir():
        raise ValueError('Module directory not found: ' + str(module_dir))
    started = time.time()
    argv = [str(wrapper), ':' + module + ':' + task, '--rerun', '--console=plain', '--no-daemon']
    command = _execute(argv, repo, evidence, timeout)
    roots = [module_dir / 'build' / 'test-results', module_dir / 'build' / 'outputs' / 'androidTest-results']
    reports = sorted(p for root in roots if root.is_dir() for p in root.rglob('*.xml')
                     if p.is_file() and not p.is_symlink() and p.stat().st_mtime >= started - 1)
    tests = parse_junit_reports(reports, expected)
    kind = 'instrumented' if 'AndroidTest' in task else 'unit'
    return _receipt('android', kind, repo, before, expected, tests, command,
                    [{'path': str(p.relative_to(repo)), 'sha256': sha(p)} for p in reports], evidence)


def run_react_native_tests(repository, output, test_paths, expected, timeout=900):
    """Run explicit Jest test files with the project's local Jest and audit its JSON report."""
    _validate_expected(expected)
    repo, evidence, before = _prepare(repository, output, timeout, 'react-native')
    if not test_paths or len(set(test_paths)) != len(test_paths):
        raise ValueError('Select explicit, unique test files')
    for relative in test_paths:
        path = (repo / relative).resolve()
        if Path(relative).is_absolute() or not path.is_relative_to(repo) or not path.is_file() or 'node_modules' in Path(relative).parts:
            raise ValueError('Test files must be project-relative sources: ' + relative)
    if {e.split('::', 1)[0] for e in expected} != set(test_paths):
        raise ValueError('Every selected test file requires an explicit expected case, and only those files')
    jest = repo / 'node_modules' / '.bin' / 'jest'
    if not jest.is_file():
        raise ValueError('Local Jest not installed (node_modules/.bin/jest); install dependencies first')
    report = evidence / 'jest-report.json'
    argv = [str(jest), '--ci', '--json', '--outputFile=' + str(report), '--runTestsByPath', *test_paths]
    command = _execute(argv, repo, evidence, timeout)
    if not report.is_file():
        raise ValueError('Jest did not write a JSON report')
    tests = parse_jest_report(report, repo, expected)
    return _receipt('react-native', 'unit', repo, before, expected, tests, command,
                    [{'path': str(report), 'sha256': sha(report)}], evidence)


def audit_junit(paths, expected):
    """Audit JUnit XML produced elsewhere (Detox, Maestro, Espresso, XCUITest exports).

    Consistency evidence only: it cannot prove when or how those tests ran.
    """
    files = [Path(p) for p in paths]
    for path in files:
        if not path.is_file() or path.is_symlink():
            raise ValueError('JUnit report must be a regular file: ' + str(path))
    tests = parse_junit_reports(files, expected)
    return {'schemaVersion': '1.0', 'scope': 'external-junit-audit', 'status': 'consistent',
            'productionReady': False, 'executionVerified': False, 'tests': tests,
            'reports': [{'path': str(p), 'sha256': sha(p)} for p in files],
            'limitation': 'Re-read of supplied reports; does not prove current-source execution'}
