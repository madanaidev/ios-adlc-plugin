"""Synthetic release checks must not certify an unavailable runtime."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from release_check import evaluate, runtime_scope
from package_plugin import package


class ReleaseScopeTests(unittest.TestCase):
    def report(self, runtimes=None):
        with patch('release_check.subprocess.run',return_value=SimpleNamespace(returncode=0,stdout='synthetic local pass',stderr='')), patch('agent_evaluations.evaluate',return_value={'offlineQualityPassed':True}):
            return evaluate(runtimes=runtimes)

    def test_default_covers_every_advertised_runtime(self):
        report=self.report()
        self.assertEqual(report['runtimeScope'],['native-ios','flutter','android','react-native'])
        check=next(c for c in report['checks'] if c['check']=='release-runtime-workflow-support')
        self.assertEqual(check['status'],'blocked')
        self.assertEqual(check['evidence']['workflowsUnavailable'],['flutter','android','react-native'])
        self.assertFalse(report['productionReady'])

    def test_native_scope_still_requires_live_execution(self):
        report=self.report(['native-ios'])
        self.assertEqual(report['runtimeScope'],['native-ios'])
        self.assertEqual(report['checks'][0]['status'],'passed')
        self.assertFalse(report['productionReady'])
        self.assertEqual(next(c for c in report['checks'] if c['check']=='live-end-to-end')['status'],'blocked')

    def test_flutter_scope_cannot_inherit_native_support(self):
        report=self.report(['flutter'])
        self.assertEqual(report['checks'][0]['status'],'blocked')
        self.assertFalse(report['productionReady'])

    def test_empty_duplicate_and_unknown_scopes_rejected(self):
        for scope in ([],['flutter','flutter'],['unknown']):
            with self.subTest(scope=scope), self.assertRaises(ValueError):runtime_scope(scope)

    def test_production_package_forwards_scope_and_refuses_failed_gates(self):
        with patch('release_check.evaluate',return_value={'productionReady':False,'checks':[]}) as gate, patch('package_plugin.ZipFile') as archive:
            with self.assertRaisesRegex(ValueError,'Production release blocked'):
                package(production=True,runtimes=['flutter'])
            gate.assert_called_once_with(None,['flutter'])
            archive.assert_not_called()

    def test_invalid_package_scope_rejected_before_archive(self):
        with patch('package_plugin.ZipFile') as archive:
            with self.assertRaises(ValueError):package(runtimes=[])
            archive.assert_not_called()
