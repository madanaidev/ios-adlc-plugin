"""Architecture migration regressions: old runs stay native; experimental gates stay closed."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from run_store import RunStore
from runtime_contract import resolve, for_store


class RuntimeContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = RunStore(Path(self.temp.name) / 'run')
        self.store.init('https://www.figma.com/design/example', self.temp.name)

    def tearDown(self):
        self.store.close()
        self.temp.cleanup()

    def test_old_run_without_profile_remains_native(self):
        self.assertEqual(for_store(self.store).name, 'native-ios')
        self.assertEqual(set(self.store.snapshot()['phases']), set(__import__('run_store').DEPENDENCIES))

    def test_unknown_runtime_never_falls_back(self):
        self.store.safe_path('project-profile.json').write_text(json.dumps({'mobileStrategy': 'unknown'}))
        with self.assertRaisesRegex(ValueError, 'Unsupported runtime'):
            for_store(self.store)

    def test_flutter_does_not_inherit_swift_gates(self):
        self.store.safe_path('project-profile.json').write_text(json.dumps({'mobileStrategy': 'flutter'}))
        with self.assertRaisesRegex(ValueError, 'experimental'):
            for_store(self.store).validate_build(self.store)
        with self.assertRaisesRegex(ValueError, 'experimental'):
            for_store(self.store).validate_test_manifest(self.temp.name, {})

    def test_native_build_gate_is_delegated(self):
        with patch('native_build_gate.validate', return_value={'verified': True}) as gate:
            self.assertEqual(resolve('native-ios').validate_build(self.store), {'verified': True})
            gate.assert_called_once_with(self.store)

    def test_runstore_uses_runtime_build_gate(self):
        with patch('quality_policy.gate'), patch('runtime_contract.Runtime.validate_build', side_effect=ValueError('runtime gate reached')):
            self.store.safe_path('xcode-receipt.json').write_text('{}')
            with self.assertRaisesRegex(ValueError, 'runtime gate reached'):
                self.store.gate('xcode')

    def test_capability_is_not_certification(self):
        info = resolve('flutter').describe()
        self.assertFalse(info['workflowEnabled'])
        self.assertFalse(info['productionCertified'])
        self.assertEqual(info['targets'], ['android', 'ios'])
