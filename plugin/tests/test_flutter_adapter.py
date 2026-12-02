"""Offline adapter tests. Simulated SDK/process output is never live Flutter evidence."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from flutter_adapter import parse_test_events, preflight, run_host_tests, source_snapshot


class FlutterAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / 'app'
        for name in ('lib', 'test', 'android', 'ios'):
            (self.repo / name).mkdir(parents=True)
        (self.repo / 'lib/main.dart').write_text('void main() {}')
        (self.repo / 'pubspec.yaml').write_text('name: offline_fixture\n')
        (self.repo / 'pubspec.lock').write_text('packages: {}\n')
        (self.repo / 'test/counter_test.dart').write_text('// Offline parser fixture only\n')
        self.expected = ['test/counter_test.dart::increments once']
        self.events = [
            {'type': 'start', 'protocolVersion': '0.1.1'},
            {'type': 'suite', 'suite': {'id': 0, 'path': str(self.repo / 'test/counter_test.dart')}},
            {'type': 'testStart', 'test': {'id': 1, 'suiteID': 0, 'name': 'increments once'}},
            {'type': 'testDone', 'testID': 1, 'result': 'success', 'skipped': False, 'hidden': False},
            {'type': 'done', 'success': True},
        ]

    def tearDown(self):
        self.temp.cleanup()

    def parse(self, events=None, expected=None):
        path = self.root / 'events.jsonl'
        path.write_text('\n'.join(json.dumps(e) for e in (self.events if events is None else events)))
        return parse_test_events(path, self.repo, self.expected if expected is None else expected)

    def test_actual_ids_come_from_events_not_claimed_counts(self):
        self.assertEqual(self.parse(), [{'id': self.expected[0], 'status': 'passed'}])

    def test_flutter_process_notification_is_not_a_test_result(self):
        self.events.insert(2, [{'event': 'test.startedProcess', 'params': {'vmServiceUri': None}}])
        self.assertEqual(len(self.parse()), 1)

    def test_arbitrary_notification_arrays_are_rejected(self):
        self.events.insert(2, [{'event': 'fake.testsPassed', 'params': {'count': 500}}])
        with self.assertRaises(ValueError):
            self.parse()

    def test_notification_cannot_replace_test_results(self):
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            self.parse([self.events[0], [{'event': 'test.startedProcess', 'params': {'vmServiceUri': None}}], self.events[-1]])

    def test_relative_and_file_uri_paths(self):
        for path in ('test/counter_test.dart', (self.repo / 'test/counter_test.dart').as_uri()):
            with self.subTest(path=path):
                events = copy.deepcopy(self.events)
                events[1]['suite']['path'] = path
                self.assertEqual(len(self.parse(events)), 1)

    def test_skips_fail(self):
        self.events[3]['skipped'] = True
        with self.assertRaisesRegex(ValueError, 'skipped'):
            self.parse()

    def test_failures_and_hidden_failures_fail(self):
        self.events[3].update(result='failure', hidden=True)
        with self.assertRaisesRegex(ValueError, 'Failed'):
            self.parse()

    def test_late_error_after_success_fails(self):
        self.events.insert(-1, {'type': 'error', 'testID': 1, 'isFailure': True})
        with self.assertRaisesRegex(ValueError, 'error'):
            self.parse()

    def test_terminal_success_is_required(self):
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            self.parse(self.events[:-1])

    def test_zero_real_tests_fail(self):
        self.events[3]['hidden'] = True
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            self.parse()

    def test_missing_expected_case_fails(self):
        with self.assertRaisesRegex(ValueError, 'missing planned'):
            self.parse(expected=['test/counter_test.dart::missing case'])

    def test_event_file_byte_limit_rejected(self):
        with patch('flutter_adapter.MAX_TEST_EVENT_BYTES',1):
            with self.assertRaisesRegex(ValueError,'byte limit'):self.parse()

    def test_event_line_limit_rejected(self):
        with patch('flutter_adapter.MAX_TEST_EVENT_LINE',5):
            with self.assertRaisesRegex(ValueError,'line exceeds'):self.parse()

    def test_event_line_count_limit_rejected(self):
        with patch('flutter_adapter.MAX_TEST_EVENT_LINES',2):
            with self.assertRaisesRegex(ValueError,'line-count'):self.parse()

    def test_non_utf8_machine_log_rejected(self):
        log=self.root/'bad.jsonl';log.write_bytes(b'\xff\xfe\n')
        with self.assertRaisesRegex(ValueError,'UTF-8'):parse_test_events(log,self.repo,self.expected)

    def test_event_stream_growth_is_limited_after_initial_stat(self):
        from types import SimpleNamespace
        with patch('flutter_adapter.MAX_TEST_EVENT_BYTES',64),patch('flutter_adapter.Path.stat',return_value=SimpleNamespace(st_size=0)):
            with self.assertRaisesRegex(ValueError,'byte/line-count'):self.parse()

    def test_hashing_does_not_read_entire_source_into_memory(self):
        import hashlib
        from flutter_adapter import sha
        file=self.root/'asset.bin';data=b'a'*2000000;file.write_bytes(data)
        with patch('flutter_adapter.Path.read_bytes',side_effect=AssertionError('unbounded read')):
            self.assertEqual(sha(file),hashlib.sha256(data).hexdigest())

    def test_unhashable_expected_ids_rejected_cleanly(self):
        with self.assertRaisesRegex(ValueError,'unique expected'):self.parse(expected=[{}])

    def test_missing_start_fails(self):
        with self.assertRaisesRegex(ValueError, 'start'):
            self.parse(self.events[1:])

    def test_unknown_protocol_fails(self):
        self.events[0]['protocolVersion'] = '9.0.0'
        with self.assertRaisesRegex(ValueError, 'protocol'):
            self.parse()

    def test_ambiguous_same_file_names_fail(self):
        extra = copy.deepcopy(self.events[2:4])
        extra[0]['test']['id'] = 2
        extra[1]['testID'] = 2
        with self.assertRaisesRegex(ValueError, 'Ambiguous'):
            self.parse(self.events[:-1] + extra + self.events[-1:])

    def test_unfinished_started_test_fails(self):
        self.events.insert(-1, {'type': 'testStart', 'test': {'id': 2, 'suiteID': 0, 'name': 'never finished'}})
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            self.parse()

    def test_events_after_done_fail(self):
        with self.assertRaisesRegex(ValueError, 'terminal'):
            self.parse(self.events + [{'type': 'error'}])

    def test_source_outside_repository_fails(self):
        outside = self.root / 'outside.dart'
        outside.write_text('// outside')
        self.events[1]['suite']['path'] = str(outside)
        with self.assertRaisesRegex(ValueError, 'inside'):
            self.parse()

    def test_untrusted_non_json_log_fails(self):
        path = self.root / 'events.jsonl'
        path.write_text('All 500 tests passed!')
        with self.assertRaisesRegex(ValueError, 'JSON'):
            parse_test_events(path, self.repo, self.expected)

    def test_snapshot_tracks_assets_and_dependency_lock(self):
        assets = self.repo / 'assets'
        assets.mkdir()
        (assets / 'photo.png').write_bytes(b'fixture')
        before = source_snapshot(self.repo)
        (self.repo / 'pubspec.lock').write_text('packages: changed')
        self.assertNotEqual(before, source_snapshot(self.repo))
        self.assertIn('assets/photo.png', before)

    def test_snapshot_rejects_external_symlink(self):
        (self.repo / 'lib/escape.dart').symlink_to(self.root / 'external')
        with self.assertRaisesRegex(ValueError, 'symlink'):
            source_snapshot(self.repo)

    def test_snapshot_tracks_nonstandard_asset_roots(self):
        custom = self.repo / 'photos'
        custom.mkdir()
        (custom / 'hero.webp').write_bytes(b'exported fixture')
        self.assertIn('photos/hero.webp', source_snapshot(self.repo))

    def test_generated_build_output_is_not_a_source_change(self):
        before = source_snapshot(self.repo)
        generated = self.repo / 'build/cache'
        generated.mkdir(parents=True)
        (generated / 'temporary').write_text('generated')
        self.assertEqual(before, source_snapshot(self.repo))

    def test_unlocked_project_cannot_run_trial(self):
        (self.repo / 'pubspec.lock').unlink()
        with self.assertRaisesRegex(ValueError, 'lock Flutter'):
            run_host_tests(self.repo, self.root / 'evidence', ['test/counter_test.dart'], self.expected)

    def test_missing_sdk_is_reported_blocked(self):
        with patch('flutter_adapter.shutil.which', return_value=None), patch('flutter_adapter.probe', return_value={'exitCode': 0, 'stdout': 'fixture Xcode'}):
            report = preflight(self.repo)
        self.assertEqual(report['status'], 'blocked')
        self.assertFalse(report['productionReady'])
        self.assertEqual(next(c['status'] for c in report['checks'] if c['check'] == 'flutter-sdk'), 'blocked')

    def test_desktop_device_cannot_satisfy_mobile_preflight(self):
        version = {'frameworkVersion': 'fixture', 'dartSdkVersion': 'fixture', 'frameworkRevision': 'fixture'}
        with patch('flutter_adapter.shutil.which', return_value='/fixture/flutter'), patch('flutter_adapter.sdk_info', return_value=version), patch('flutter_adapter.probe', return_value={'exitCode': 0, 'stdout': json.dumps([{'id': 'macos', 'targetPlatform': 'darwin', 'isSupported': True}])}):
            report = preflight(self.repo, ('android',))
        self.assertEqual(next(c['status'] for c in report['checks'] if c['check'] == 'android-device'), 'blocked')

    def test_missing_sdk_never_writes_success_receipt(self):
        with patch('flutter_adapter.shutil.which', return_value=None):
            with self.assertRaisesRegex(ValueError, 'unavailable'):
                run_host_tests(self.repo, self.root / 'evidence', ['test/counter_test.dart'], self.expected)
        self.assertFalse(list(self.root.rglob('flutter-host-test-receipt.json')))

    def test_host_runner_rejects_device_tests(self):
        with self.assertRaisesRegex(ValueError, 'Host-test'):
            run_host_tests(self.repo, self.root / 'evidence', ['integration_test/app_test.dart'], self.expected)

    def test_host_raster_output_cannot_mutate_app_inputs(self):
        with self.assertRaisesRegex(ValueError, 'outside'):
            run_host_tests(self.repo, self.root / 'evidence', ['test/counter_test.dart'], self.expected,
                           capture_directory=self.repo / 'captures')

    def test_expected_ids_must_match_selected_files(self):
        with self.assertRaisesRegex(ValueError, 'Expected IDs'):
            run_host_tests(self.repo, self.root / 'evidence', ['test/counter_test.dart'], ['test/other_test.dart::case'])

    def test_every_selected_file_needs_an_expected_case(self):
        (self.repo/'test/other_test.dart').write_text('// synthetic second source')
        with self.assertRaisesRegex(ValueError,'Every selected'):
            run_host_tests(self.repo,self.root/'evidence',['test/counter_test.dart','test/other_test.dart'],self.expected)

    def simulated_run(self, code=0, mutate=False):
        def process(argv, **kwargs):
            kwargs['stdout'].write(('\n'.join(json.dumps(e) for e in self.events)).encode())
            if mutate:
                (self.repo / 'lib/main.dart').write_text('changed while running')
            return code
        with patch('flutter_adapter.shutil.which', return_value='/fixture/flutter'), patch('flutter_adapter.sdk_info', return_value={'frameworkVersion': 'fixture', 'dartSdkVersion': 'fixture', 'frameworkRevision': 'fixture'}), patch('flutter_adapter.run_logged', side_effect=process):
            return run_host_tests(self.repo, self.root / 'evidence', ['test/counter_test.dart'], self.expected)

    def test_normalized_receipt_is_explicitly_not_lifecycle_acceptance(self):
        report = self.simulated_run()
        self.assertFalse(report['lifecycleAcceptance'])
        self.assertFalse(report['productionReady'])
        self.assertEqual(report['target'], 'host')
        self.assertTrue(Path(report['receipt']).is_file())

    def test_nonzero_exit_never_writes_success_receipt(self):
        with self.assertRaisesRegex(ValueError, 'preserved logs'):
            self.simulated_run(code=1)
        self.assertFalse(list(self.root.rglob('flutter-host-test-receipt.json')))
        self.assertTrue(list(self.root.rglob('command.json')))

    def test_source_mutation_never_writes_success_receipt(self):
        with self.assertRaisesRegex(ValueError, 'changed'):
            self.simulated_run(mutate=True)
        self.assertFalse(list(self.root.rglob('flutter-host-test-receipt.json')))
