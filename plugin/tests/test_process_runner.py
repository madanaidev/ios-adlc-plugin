"""Real local subprocesses exercise timeout cleanup; no Flutter claims."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from process_runner import run_logged
from flutter_adapter import probe


class ProcessRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = (self.root / 'stdout').open('wb')
        self.err = (self.root / 'stderr').open('wb')

    def tearDown(self):
        self.out.close()
        self.err.close()
        self.tmp.cleanup()

    def run_code(self, source, **options):
        return run_logged([sys.executable, '-c', source], cwd=self.root,
                          stdout=self.out, stderr=self.err, **options)

    def test_success_streams_logs_and_supplies_eof_stdin(self):
        code = self.run_code("import sys; print('out'); print('err', file=sys.stderr); assert sys.stdin.read()==''", timeout=5)
        self.out.flush(); self.err.flush()
        self.assertEqual(code, 0)
        self.assertEqual((self.root / 'stdout').read_text(), 'out\n')
        self.assertEqual((self.root / 'stderr').read_text(), 'err\n')

    def test_nonzero_exit_preserved(self):
        self.assertEqual(self.run_code('raise SystemExit(7)', timeout=5), 7)

    def test_missing_executable(self):
        self.assertEqual(run_logged([str(self.root / 'missing')], cwd=self.root,
                                    stdout=self.out, stderr=self.err, timeout=5), 127)

    def test_timeout_retains_partial_log(self):
        code = self.run_code("import time; print('started', flush=True); time.sleep(10)", timeout=.3, grace=.1)
        self.out.flush()
        self.assertEqual(code, 124)
        self.assertEqual((self.root / 'stdout').read_text(), 'started\n')

    @unittest.skipUnless(os.name == 'posix', 'POSIX session isolation')
    def test_timeout_kills_descendant_even_when_leader_exits_on_term(self):
        # Child installs SIGTERM-ignore before parent signals readiness. Its
        # delayed marker must never appear after the owning group times out.
        child = "import signal,time,pathlib; signal.signal(signal.SIGTERM,signal.SIG_IGN); pathlib.Path('ready').touch(); time.sleep(1.2); pathlib.Path('escaped').touch(); time.sleep(10)"
        parent = ("import subprocess,sys,time,pathlib; "
                  "subprocess.Popen([sys.executable,'-c'," + repr(child) + "]); "
                  "\nwhile not pathlib.Path('ready').exists(): time.sleep(.01)"
                  "\nprint('ready',flush=True); time.sleep(10)")
        self.assertEqual(self.run_code(parent, timeout=.6, grace=.1), 124)
        self.assertTrue((self.root / 'ready').exists())
        time.sleep(.9)
        self.assertFalse((self.root / 'escaped').exists())

    def test_environment_cwd_and_arguments_are_literal(self):
        value = '$(touch forbidden); `echo secret`'
        env = {**os.environ, 'ADLC_TEST_LITERAL': value}
        code = self.run_code("import os,json; print(json.dumps([os.getcwd(),os.environ['ADLC_TEST_LITERAL']]))", timeout=5, env=env)
        self.out.flush()
        self.assertEqual(code, 0)
        self.assertEqual(json.loads((self.root / 'stdout').read_text()), [str(self.root.resolve()), value])
        self.assertFalse((self.root / 'forbidden').exists())

    def test_invalid_parameters_do_not_spawn(self):
        with patch('process_runner.subprocess.Popen') as spawn:
            for timeout in (0, -1, 3601, True, float('nan'), float('inf')):
                with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                    self.run_code('pass', timeout=timeout)
            for argv in ('echo unsafe', [], [''], ['bad\x00arg']):
                with self.subTest(argv=argv), self.assertRaises(ValueError):
                    run_logged(argv, cwd=self.root, stdout=self.out, stderr=self.err, timeout=5)
            spawn.assert_not_called()

    @unittest.skipUnless(os.name == 'posix', 'POSIX process group')
    def test_interrupt_cleans_up_and_propagates(self):
        process = Mock(pid=12345)
        process.wait.side_effect = [KeyboardInterrupt(), 0, 0]
        with patch('process_runner.subprocess.Popen', return_value=process), patch('process_runner.os.killpg') as kill:
            with self.assertRaises(KeyboardInterrupt):
                self.run_code('pass', timeout=5)
            self.assertEqual(kill.call_count, 2)
            self.assertEqual({call.args[0] for call in kill.call_args_list}, {12345})

    def test_invalid_cleanup_grace_does_not_spawn(self):
        for grace in (0, 11, True, float('nan')):
            with self.subTest(grace=grace), self.assertRaises(ValueError):
                self.run_code('pass', timeout=5, grace=grace)

    def test_probe_reads_actual_stdout_and_stderr(self):
        report=probe([sys.executable,'-c',"import sys; print('version'); print('diagnostic',file=sys.stderr)"])
        self.assertEqual(report['exitCode'],0)
        self.assertEqual(report['stdout'],'version\n')
        self.assertEqual(report['stderr'],'diagnostic\n')

    def test_probe_output_over_limit_is_not_successful_json(self):
        with patch('flutter_adapter.MAX_PROBE_OUTPUT',64):
            report=probe([sys.executable,'-c',"print('x'*100)"])
        self.assertEqual(report['exitCode'],125)
        self.assertEqual(report['stdout'],'')
        self.assertEqual(report['stderr'],'ProbeOutputLimitExceeded')

    def test_probe_timeout_is_not_success(self):
        report=probe([sys.executable,'-c','import time;time.sleep(10)'],timeout=.1)
        self.assertEqual(report['exitCode'],124)
        self.assertEqual(report['stderr'],'TimeoutExpired')

    def test_probe_missing_executable_is_not_success(self):
        report=probe([str(self.root/'missing')])
        self.assertEqual(report['exitCode'],127)
