"""Offline Android/React Native adapter tests. Fake tools are never live evidence."""
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import mobile_adapters as m
from runtime_contract import RUNTIMES

JUNIT_PASS = '''<?xml version="1.0"?>
<testsuite name="com.example.LoginViewModelTest" tests="2">
  <testcase classname="com.example.LoginViewModelTest" name="rejectsEmptyEmail" time="0.01"/>
  <testcase classname="com.example.LoginViewModelTest" name="submitsValidCredentials" time="0.02"/>
</testsuite>
'''


def executable(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('#!/bin/sh\n' + body)
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


class AndroidAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / 'android-app'
        (self.repo / 'app/src/main/java/com/example').mkdir(parents=True)
        (self.repo / 'settings.gradle.kts').write_text('include(":app")\n')
        (self.repo / 'app/build.gradle.kts').write_text('plugins {}\n')
        (self.repo / 'app/src/main/java/com/example/Login.kt').write_text('class Login\n')
        self.expected = ['com.example.LoginViewModelTest::rejectsEmptyEmail']
        self.out = self.root / 'evidence'

    def tearDown(self):
        self.temp.cleanup()

    def gradlew(self, xml=JUNIT_PASS, code=0):
        report = 'app/build/test-results/testDebugUnitTest/TEST-com.example.LoginViewModelTest.xml'
        body = 'mkdir -p "$(dirname %s)"\ncat > %s <<\'XML\'\n%sXML\nexit %d\n' % (report, report, xml, code)
        executable(self.repo / 'gradlew', body)

    def test_passing_run_writes_schema_valid_receipt(self):
        self.gradlew()
        result = m.run_android_tests(self.repo, self.out, self.expected)
        self.assertEqual(result['runtime'], 'android')
        self.assertEqual(result['testKind'], 'unit')
        self.assertEqual(len(result['tests']), 2)
        self.assertFalse(result['productionReady'])
        self.assertIn('--rerun', result['command']['argv'])
        self.assertTrue(Path(result['receipt']).is_file())

    def test_failed_skipped_and_missing_tests_are_rejected(self):
        cases = {
            'failure': JUNIT_PASS.replace('time="0.01"/>', 'time="0.01"><failure message="x"/></testcase>'),
            'skipped': JUNIT_PASS.replace('time="0.01"/>', 'time="0.01"><skipped/></testcase>'),
            'missing': JUNIT_PASS.replace('rejectsEmptyEmail', 'somethingElse'),
        }
        for label, xml in cases.items():
            with self.subTest(label=label):
                self.gradlew(xml)
                with self.assertRaises(ValueError):
                    m.run_android_tests(self.repo, self.out, self.expected)

    def test_nonzero_gradle_exit_keeps_logs_and_writes_no_receipt(self):
        self.gradlew(code=1)
        with self.assertRaisesRegex(ValueError, 'preserved logs'):
            m.run_android_tests(self.repo, self.out, self.expected)
        self.assertFalse(list(self.out.rglob('mobile-host-test-receipt.json')))

    def test_stale_reports_from_earlier_builds_do_not_count(self):
        stale = self.repo / 'app/build/test-results/testDebugUnitTest/TEST-old.xml'
        stale.parent.mkdir(parents=True)
        stale.write_text(JUNIT_PASS)
        os.utime(stale, (1, 1))
        executable(self.repo / 'gradlew', 'exit 0\n')
        with self.assertRaisesRegex(ValueError, 'No JUnit XML'):
            m.run_android_tests(self.repo, self.out, self.expected)

    def test_evidence_inside_repository_and_unsafe_task_rejected(self):
        self.gradlew()
        with self.assertRaises(ValueError):
            m.run_android_tests(self.repo, self.repo / 'evidence', self.expected)
        with self.assertRaises(ValueError):
            m.run_android_tests(self.repo, self.out, self.expected, task='test; rm -rf /')

    def test_source_change_during_execution_rejected(self):
        self.gradlew()
        body = (self.repo / 'gradlew').read_text().replace('exit 0', 'echo changed >> app/src/main/java/com/example/Login.kt\nexit 0')
        (self.repo / 'gradlew').write_text(body)
        with self.assertRaisesRegex(ValueError, 'changed during'):
            m.run_android_tests(self.repo, self.out, self.expected)

    def test_preflight_reports_blockers_without_executing(self):
        with patch.dict(os.environ, {'ANDROID_HOME': '', 'ANDROID_SDK_ROOT': ''}), patch('mobile_adapters.shutil.which', return_value=None):
            report = m.preflight('android', self.repo)
        self.assertEqual(report['status'], 'blocked')
        self.assertEqual(next(c for c in report['checks'] if c['check'] == 'android-project')['status'], 'passed')
        with self.assertRaises(ValueError):
            m.preflight('android', self.repo, ['ios'])


class ReactNativeAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / 'rn-app'
        (self.repo / '__tests__').mkdir(parents=True)
        (self.repo / 'package.json').write_text(json.dumps({'dependencies': {'react-native': '0.76.0'}, 'devDependencies': {'jest': '29.7.0'}}))
        (self.repo / 'package-lock.json').write_text('{}')
        (self.repo / 'App.tsx').write_text('export default function App() {}\n')
        self.test_file = '__tests__/Login.test.tsx'
        (self.repo / self.test_file).write_text('// fixture\n')
        self.expected = [self.test_file + '::Login rejects empty email']
        self.out = self.root / 'evidence'

    def tearDown(self):
        self.temp.cleanup()

    def report(self, **overrides):
        data = {'success': True, 'numFailedTests': 0, 'numPendingTests': 0, 'numTodoTests': 0,
                'numRuntimeErrorTestSuites': 0, 'numFailedTestSuites': 0,
                'testResults': [{'name': str(self.repo / self.test_file), 'status': 'passed', 'assertionResults': [
                    {'fullName': 'Login rejects empty email', 'status': 'passed'},
                    {'fullName': 'Login submits valid credentials', 'status': 'passed'}]}]}
        data.update(overrides)
        return data

    def jest(self, data, code=0):
        body = 'for a in "$@"; do case "$a" in --outputFile=*) out="${a#--outputFile=}";; esac; done\n'
        body += "cat > \"$out\" <<'JSON'\n%s\nJSON\nexit %d\n" % (json.dumps(data), code)
        executable(self.repo / 'node_modules/.bin/jest', body)

    def test_passing_run_writes_receipt_and_ignores_node_modules_in_snapshot(self):
        self.jest(self.report())
        result = m.run_react_native_tests(self.repo, self.out, [self.test_file], self.expected)
        self.assertEqual(result['runtime'], 'react-native')
        self.assertEqual(len(result['tests']), 2)
        self.assertFalse(any(p.startswith('node_modules') for p in result['sourceFiles']))

    def test_skipped_todo_and_failed_results_rejected(self):
        skipped = self.report()
        skipped['testResults'][0]['assertionResults'][1]['status'] = 'pending'
        for label, data in {'pending-count': self.report(numPendingTests=1), 'todo': self.report(numTodoTests=1),
                            'failed': self.report(success=False, numFailedTests=1), 'case-status': skipped}.items():
            with self.subTest(label=label):
                self.jest(data)
                with self.assertRaises(ValueError):
                    m.run_react_native_tests(self.repo, self.out, [self.test_file], self.expected)

    def test_expected_ids_must_cover_exactly_the_selected_files(self):
        self.jest(self.report())
        with self.assertRaises(ValueError):
            m.run_react_native_tests(self.repo, self.out, [self.test_file], ['other.test.tsx::x'])
        with self.assertRaises(ValueError):
            m.run_react_native_tests(self.repo, self.out, ['../outside.test.tsx'], self.expected)

    def test_suite_outside_repository_rejected(self):
        data = self.report()
        data['testResults'][0]['name'] = '/tmp/elsewhere.test.tsx'
        self.jest(data)
        with self.assertRaises(ValueError):
            m.run_react_native_tests(self.repo, self.out, [self.test_file], self.expected)

    def test_non_react_native_project_rejected(self):
        (self.repo / 'package.json').write_text(json.dumps({'dependencies': {'react': '18'}}))
        with self.assertRaisesRegex(ValueError, 'React Native'):
            m.source_snapshot(self.repo, 'react-native')


class JunitAuditAndContractTests(unittest.TestCase):
    def test_external_junit_audit_never_claims_execution(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'detox.xml'
            path.write_text(JUNIT_PASS)
            report = m.audit_junit([path], ['com.example.LoginViewModelTest::submitsValidCredentials'])
        self.assertFalse(report['executionVerified'])
        self.assertEqual(report['status'], 'consistent')

    def test_new_runtimes_are_advertised_but_not_workflow_enabled(self):
        for name in ('android', 'react-native'):
            self.assertIn(name, RUNTIMES)
            self.assertFalse(RUNTIMES[name].workflow_enabled)
            with self.assertRaises(ValueError):
                RUNTIMES[name].require_workflow()


if __name__ == '__main__':
    unittest.main()
