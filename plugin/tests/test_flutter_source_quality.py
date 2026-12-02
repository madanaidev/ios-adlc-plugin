"""Static Dart subset checks, not Flutter execution evidence."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from flutter_source_quality import inspect, declarations, audit, audit_execution


class FlutterSourceQualityTests(unittest.TestCase):
    def source(self,body="expect(subject.count, 1);",name='changes value',kind='test',tail=''):
        return "void main(){ "+kind+"('"+name+"', () async {"+body+"}"+tail+"); }"

    def test_production_state_assertion_is_static_only(self):
        r=inspect(self.source(), 'unit-tests')
        self.assertEqual(r['status'],'static-source-check-passed')
        self.assertFalse(r['semanticOracleAcceptance']);self.assertFalse(r['executionVerified'])

    def test_widget_oracle_is_ui_source(self):
        r=inspect(self.source("await tester.tap(find.byKey(key)); expect(find.text('done'), findsOneWidget);",kind='testWidgets'),'ui-tests')
        self.assertEqual(r['status'],'static-source-check-passed')

    def test_nested_group_names_match_reporter(self):
        s="void main(){group('outer',(){ group('inner',(){test('action',(){expect(subject.value, 2);});});});}"
        self.assertEqual(set(declarations(s)),{'outer inner action'})

    def test_nested_block_comments_and_string_delimiters(self):
        s=self.source("/* outer /* test('fake',(){}) */ end */ final text = r'// { }'; expect(subject.text, text);")
        self.assertEqual(inspect(s,'unit-tests')['status'],'static-source-check-passed')

    def test_expect_in_comment_or_string_is_not_oracle(self):
        for body in ("// expect(subject.x, 2);\n subject.act();", "final doc = 'expect(subject.x, 2)';"):
            with self.subTest(body=body):self.assertEqual(inspect(self.source(body),'unit-tests')['status'],'blocked')

    def test_constants_and_aliases_rejected(self):
        for body in ('expect(true,isTrue);','expect(false,isFalse);','expect(1,equals(1));',"expect('x','x');",'final ok = true; expect(ok,isTrue);'):
            with self.subTest(body=body):self.assertEqual(inspect(self.source(body),'unit-tests')['status'],'blocked')

    def test_self_comparisons_rejected(self):
        for matcher in ('subject.value','equals(subject.value)','same(subject.value)'):
            with self.subTest(matcher=matcher):self.assertEqual(inspect(self.source('expect(subject.value,'+matcher+');'),'unit-tests')['status'],'blocked')

    def test_helper_only_test_requires_review(self):
        self.assertEqual(inspect(self.source('checkEverything(subject);'),'unit-tests')['status'],'blocked')

    def test_mutated_callback_counter_is_not_an_immutable_constant(self):
        body='var changes = 0; subject.addListener(() => changes++); subject.act(); expect(changes, 1);'
        self.assertEqual(inspect(self.source(body),'unit-tests')['status'],'static-source-check-passed')

    def test_fake_member_expect_not_direct_assertion(self):
        self.assertEqual(inspect(self.source('subject.expect(subject.value, 2);'),'unit-tests')['status'],'blocked')

    def test_duplicate_executable_bodies_rejected(self):
        s=self.source()+self.source(name='another name')
        self.assertEqual(inspect(s,'unit-tests')['status'],'blocked')

    def test_different_literal_oracles_are_distinct(self):
        s=self.source()+self.source('expect(subject.count, 2);',name='second')
        self.assertEqual(inspect(s,'unit-tests')['status'],'static-source-check-passed')

    def test_duplicate_full_names_rejected(self):
        with self.assertRaisesRegex(ValueError,'Duplicate full'):declarations(self.source()+self.source())

    def test_skips_and_computed_skip_rejected(self):
        for value in ('true',"'reason'",'false || true','condition'):
            with self.subTest(value=value),self.assertRaisesRegex(ValueError,'Skipped'):
                declarations(self.source(tail=', skip: '+value))

    def test_literal_false_skip_allowed(self):
        self.assertEqual(len(declarations(self.source(tail=', skip: false'))),1)

    def test_skipped_group_rejected(self):
        with self.assertRaisesRegex(ValueError,'Skipped'):
            declarations("group('g',(){ test('a',(){expect(subject.x,2);}); },skip:true);")

    def test_interpolated_or_dynamic_names_rejected(self):
        for source in (self.source(name='$dynamic'),"test(name,(){expect(subject.x,2);});"):
            with self.subTest(source=source),self.assertRaises(ValueError):declarations(source)

    def test_raw_name_dollar_is_literal(self):
        s="test(r'literal $name',(){expect(subject.x,2);});"
        self.assertEqual(set(declarations(s)),{'literal $name'})

    def test_arrow_or_indirect_callback_rejected(self):
        for s in ("test('name',()=> check());","test('name',helper);"):
            with self.subTest(s=s),self.assertRaises(ValueError):declarations(s)

    def test_unterminated_lexical_constructs_rejected(self):
        for s in ("/* missing", "test('missing", 'void main(){'):
            with self.subTest(s=s),self.assertRaises(ValueError):declarations(s)

    def test_unit_and_widget_layer_cannot_be_swapped(self):
        self.assertEqual(inspect(self.source(kind='testWidgets'),'unit-tests')['status'],'blocked')
        self.assertEqual(inspect(self.source(),'ui-tests')['status'],'blocked')

    def test_unimplemented_test_rejected(self):
        self.assertEqual(inspect(self.source('throw UnimplementedError(); expect(subject.x,2);'),'unit-tests')['status'],'blocked')

    def test_manifest_binds_current_hash_and_exact_reporter_names(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'test').mkdir();path=root/'test/value_test.dart';path.write_text(self.source())
            manifest={'schemaVersion':'1.0','kind':'unit-tests','entries':[{'path':'test/value_test.dart','sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'requirementIds':['FR-001'],'testIds':['test/value_test.dart::changes value']}]}
            spec=root/'manifest.json';spec.write_text(json.dumps(manifest))
            self.assertEqual(audit(root,spec)['testCount'],1)
            path.write_text(self.source('expect(subject.count,2);'))
            with self.assertRaisesRegex(ValueError,'Stale'):audit(root,spec)

    def test_manifest_wrong_group_or_extra_test_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'test').mkdir();path=root/'test/value_test.dart';path.write_text(self.source())
            manifest={'schemaVersion':'1.0','kind':'unit-tests','entries':[{'path':'test/value_test.dart','sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'requirementIds':['FR-001'],'testIds':['test/value_test.dart::wrong']}]}
            spec=root/'manifest.json';spec.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError,'exact full'):audit(root,spec)

    def test_source_host_gate_requires_exact_executed_identity_set(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);receipt=root/'receipt.json';receipt.write_text('{}')
            report={'manifestSha256':'a'*64,'kind':'unit-tests','gaps':[],'files':[{'path':'test/a_test.dart','tests':{'case':{'bodySha256':'b'*64}}}]}
            with patch('flutter_source_quality.audit',return_value=report),patch('flutter_behavior_audit.verify_receipt',return_value=({'test/a_test.dart::case'},{'expectedTestIds':['test/a_test.dart::case']})):
                result=audit_execution(root,['manifest.json'],receipt)
                self.assertTrue(result['hostCaseMappingsVerified']);self.assertFalse(result['productionReady'])
                self.assertEqual(result['layers'],['unit-tests'])
            with patch('flutter_source_quality.audit',return_value=report),patch('flutter_behavior_audit.verify_receipt',return_value=({'test/other_test.dart::case'},{})):
                with self.assertRaisesRegex(ValueError,'exactly cover'):audit_execution(root,['manifest.json'],receipt)

    def test_source_host_gate_retains_static_failures(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);receipt=root/'receipt.json';receipt.write_text('{}')
            report={'manifestSha256':'a'*64,'kind':'unit-tests','gaps':[{'reason':'constant assertion'}],'files':[{'path':'test/a_test.dart','tests':{'case':{'bodySha256':'b'*64}}}]}
            with patch('flutter_source_quality.audit',return_value=report),patch('flutter_behavior_audit.verify_receipt',return_value=({'test/a_test.dart::case'},{'expectedTestIds':['test/a_test.dart::case']})):
                result=audit_execution(root,['manifest.json'],receipt)
                self.assertEqual(result['status'],'blocked');self.assertFalse(result['hostCaseMappingsVerified'])

    def test_source_host_gate_rejects_incidental_unplanned_execution(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);receipt=root/'receipt.json';receipt.write_text('{}')
            report={'manifestSha256':'a'*64,'kind':'unit-tests','gaps':[],'files':[{'path':'test/a_test.dart','tests':{'case':{'bodySha256':'b'*64}}}]}
            with patch('flutter_source_quality.audit',return_value=report),patch('flutter_behavior_audit.verify_receipt',return_value=({'test/a_test.dart::case'},{'expectedTestIds':[]})):
                with self.assertRaisesRegex(ValueError,'planned expected'):audit_execution(root,['manifest.json'],receipt)

    def test_source_host_gate_rejects_duplicate_layers_or_manifests(self):
        with self.assertRaisesRegex(ValueError,'Unique explicit'):audit_execution('.',[], 'unused')
        with self.assertRaisesRegex(ValueError,'Unique explicit'):audit_execution('.',['x','x'],'unused')
        report={'kind':'unit-tests','files':[]}
        with patch('flutter_source_quality.audit',return_value=report):
            with self.assertRaisesRegex(ValueError,'per test layer'):audit_execution('.',['x','y'],'unused')
