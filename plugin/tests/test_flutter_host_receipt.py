"""Adversarial offline host receipts; no SDK/provider attestation is claimed."""
import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import test_flutter_behavior_audit as fixtures
from flutter_behavior_audit import verify_receipt
from flutter_adapter import sha,parse_test_events,source_snapshot


class HostReceiptTests(unittest.TestCase):
    def setUp(self):
        self.fixture=fixtures.BehaviorAuditTests();self.fixture.setUp()
        self.path=self.fixture.receipt
        self.receipt=json.loads(self.path.read_text())

    def tearDown(self):self.fixture.tearDown()

    def verify(self):
        self.path.write_text(json.dumps(self.receipt))
        return verify_receipt(self.fixture.repo,self.path)

    def test_complete_scoped_fixture_is_consistency_only(self):
        ids,receipt=self.verify()
        self.assertEqual(len(ids),10);self.assertFalse(receipt['productionReady'])

    def test_missing_sdk_or_command_identity_rejected(self):
        for field in ('sdk','argv'):
            original=copy.deepcopy(self.receipt)
            if field=='sdk':self.receipt.pop('sdk')
            else:self.receipt['command'].pop('argv')
            with self.subTest(field=field),self.assertRaises(ValueError):self.verify()
            self.receipt=original

    def test_sdk_must_have_all_nonblank_identity_fields(self):
        for field in ('frameworkVersion','dartSdkVersion','frameworkRevision'):
            old=self.receipt['sdk'][field];self.receipt['sdk'][field]=' '
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'SDK identity'):self.verify()
            self.receipt['sdk'][field]=old

    def test_invented_acceptance_fields_rejected(self):
        self.receipt['nativeVerified']=True
        with self.assertRaises(ValueError):self.verify()

    def test_non_flutter_or_wrong_flags_cannot_reuse_machine_log(self):
        cases=[['python','fake.py'],['flutter','test','--pub','--machine','test/controls_test.dart'],
               ['flutter','drive','--no-pub','--machine','test/controls_test.dart'],
               ['flutter','test','--no-pub','test/controls_test.dart'],
               ['flutter','test','--no-pub','--machine','--help']]
        for argv in cases:
            self.receipt['command']['argv']=argv
            with self.subTest(argv=argv),self.assertRaises(ValueError):self.verify()

    def test_relabelled_command_selection_rejected(self):
        path=self.fixture.repo/'test/other_test.dart';path.write_text('// synthetic alternate file')
        self.receipt['sourceFiles']=source_snapshot(self.fixture.repo)
        self.receipt['command']['argv'][-1]='test/other_test.dart'
        with self.assertRaisesRegex(ValueError,'selected files differ'):self.verify()

    def test_duplicate_or_uncontained_command_files_rejected(self):
        original=self.receipt['command']['argv'][:4]
        for selected in (['test/controls_test.dart']*2,['../test/controls_test.dart'],['test/../test/controls_test.dart'],['test//controls_test.dart']):
            self.receipt['command']['argv']=original+selected
            with self.subTest(selected=selected),self.assertRaises(ValueError):self.verify()

    def test_capture_define_binds_an_external_absolute_path(self):
        argv=self.receipt['command']['argv'][:4]
        for capture in ('relative-output',str(self.fixture.repo/'captures')):
            self.receipt['command']['argv']=argv+['--dart-define=CAPTURE_DIR='+capture,'test/controls_test.dart']
            with self.subTest(capture=capture),self.assertRaisesRegex(ValueError,'capture command'):self.verify()
        self.receipt['command']['argv']=argv+['--dart-define=CAPTURE_DIR='+str(self.fixture.root/'captures'),'test/controls_test.dart']
        self.assertEqual(len(self.verify()[0]),10)

    def test_extra_flags_and_nul_arguments_rejected(self):
        for value in ('--update-goldens','--dart-define=OTHER=secret','test/controls_test.dart\x00'):
            self.receipt['command']['argv']=['flutter','test','--no-pub','--machine',value]
            with self.subTest(value=value),self.assertRaises(ValueError):self.verify()

    def test_wrong_or_unformatted_expected_file_id_rejected(self):
        for identifier in ('not-an-identity','test/controls_test.dart::   ','test/wrong_test.dart::case'):
            original=self.receipt['expectedTestIds']
            self.receipt['expectedTestIds']=[identifier]
            with self.subTest(identifier=identifier),self.assertRaises(ValueError):self.verify()
            self.receipt['expectedTestIds']=original

    def test_log_symlink_rejected_even_with_matching_hash(self):
        log=self.fixture.logs/'tests.jsonl';target=self.fixture.logs/'other.jsonl'
        log.rename(target);log.symlink_to(target)
        with self.assertRaisesRegex(ValueError,'linked'):self.verify()

    def test_log_alias_name_cannot_replace_runner_layout(self):
        alias=self.fixture.logs/'alias.jsonl';alias.write_bytes((self.fixture.logs/'tests.jsonl').read_bytes())
        self.receipt['command']['stdout']=str(alias)
        with self.assertRaisesRegex(ValueError,'log missing'):self.verify()

    def test_receipt_symlink_rejected(self):
        linked=self.fixture.logs/'linked.json';linked.symlink_to(self.path)
        with self.assertRaisesRegex(ValueError,'receipt symlink'):verify_receipt(self.fixture.repo,linked)

    def test_receipt_size_checked_before_decode(self):
        with patch('flutter_behavior_audit.MAX_HOST_RECEIPT_BYTES',1):
            with self.assertRaisesRegex(ValueError,'size limit'):self.verify()

    def test_executed_source_must_be_in_command_selection(self):
        h=self.fixture;other=h.repo/'test/other_test.dart';other.write_text('// Offline unexpected source')
        self.receipt['sourceFiles']=source_snapshot(h.repo)
        events=h.events[:-1]+[
            {'type':'suite','suite':{'id':1,'path':str(other)}},
            {'type':'testStart','test':{'id':999,'suiteID':1,'name':'unexpected'}},
            {'type':'testDone','testID':999,'result':'success','skipped':False,'hidden':False},h.events[-1]]
        log=h.logs/'tests.jsonl';log.write_text('\n'.join(json.dumps(e) for e in events))
        self.receipt['command']['stdoutSha256']=sha(log)
        self.receipt['tests']=parse_test_events(log,h.repo,self.receipt['expectedTestIds'])
        with self.assertRaisesRegex(ValueError,'Executed host source'):self.verify()

    def test_existing_archived_receipt_relocation_keeps_strict_argv(self):
        from flutter_portable import create,restore,audit
        bundle=self.fixture.root/'portable';restored=self.fixture.root/'restored'
        create(self.fixture.repo,self.path,bundle);restore(bundle,restored)
        self.assertEqual(audit(bundle,restored)['hostCaseCount'],10)
