"""Offline input diagnostics; schema checks never grant approval."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
import test_flutter_requirement_evidence as fixtures
from flutter_evidence_inputs import audit
from adlc import atomic


class EvidenceInputTests(unittest.TestCase):
 def setUp(self):
  self.fixture=fixtures.RequirementEvidenceTests();self.fixture.setUp();f=self.fixture
  self.args=[f.host.imported,f.requirements,f.srs,f.host.packet]
 def tearDown(self):self.fixture.tearDown()
 def test_valid_inputs_still_need_execution_and_review(self):
  r=audit(*self.args);self.assertEqual(r['status'],'needs-executable-evidence-and-independent-review')
  for key in ('implementationApproved','nativeVerified','visualAcceptance','productionReady'):self.assertFalse(r[key])
 def test_missing_three_inputs_reported_together(self):
  for p in self.args[1:]:p.unlink()
  r=audit(*self.args);self.assertEqual(len(r['gaps']),3);self.assertEqual(r['status'],'needs-canonical-evidence-inputs')
 def test_prose_is_not_silently_converted_to_canonical_srs(self):
  self.fixture.srs.write_text('# SRS\nReviewed earlier, tests passed.')
  r=audit(*self.args);self.assertEqual(r['artifacts']['srs-model']['validationStatus'],'invalid');self.assertFalse(r['inputChecksComplete'])
 def test_bad_schema_reported_with_other_missing_inputs(self):
  atomic(self.fixture.requirements,{'schemaVersion':'1.0'});self.fixture.srs.unlink()
  r=audit(*self.args);self.assertTrue(any(g['artifact']=='requirements' for g in r['gaps']));self.assertTrue(any(g['artifact']=='srs-model' for g in r['gaps']))
 def test_srs_omitted_screen_is_gap(self):
  self.fixture.model['screens'][0]['screenId']='other';self.fixture.write();self.assertTrue(audit(*self.args)['gaps'])
 def test_stale_packet_source_is_gap(self):
  self.fixture.host.data['sourceBindings']['S']['referenceSha256']='f'*64;self.fixture.write()
  self.assertTrue(any('Stale' in g['reason'] for g in audit(*self.args)['gaps']))
 def test_unresolved_requirement_and_questions_remain_gaps(self):
  self.fixture.req['requirements'][0]['source']['kind']='unknown';self.fixture.req['openQuestions']=['What is saved?'];self.fixture.write()
  self.assertEqual(len(audit(*self.args)['gaps']),2)
 def test_import_tampering_is_invalid_not_a_documentation_gap(self):
  (self.fixture.host.imported/'evidence/views/1-1.json').write_text('{}')
  with self.assertRaisesRegex(ValueError,'changed imported'):audit(*self.args)
 def test_cli_writes_missing_input_report_and_returns_two(self):
  f=self.fixture;f.srs.unlink();out=f.host.root/'inputs-report.json'
  cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'evidence-input-audit']
  for key,value in {'import-root':self.args[0],'requirements':self.args[1],'srs-model':self.args[2],'packet':self.args[3],'out':out}.items():cmd.extend(['--'+key,str(value)])
  result=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(result.returncode,2,result.stderr);self.assertFalse(json.loads(out.read_text())['productionReady'])

 def test_duplicate_requirement_ids_are_not_valid_coverage(self):
  import copy
  self.fixture.req['requirements'].append(copy.deepcopy(self.fixture.req['requirements'][0]));self.fixture.write()
  self.assertTrue(any('unique requirement' in g['reason'] for g in audit(*self.args)['gaps']))
 def test_unknown_requirement_screens_are_gaps(self):
  self.fixture.req['requirements'][0]['screens']=['not-imported'];self.fixture.write()
  self.assertTrue(any('known requirement screens' in g['reason'] for g in audit(*self.args)['gaps']))
 def test_unknown_srs_requirement_ids_are_gaps(self):
  self.fixture.model['screens'][0]['requirementIds']=['FR-OTHER'];self.fixture.write()
  self.assertTrue(any('unknown requirement IDs' in g['reason'] for g in audit(*self.args)['gaps']))
 def test_missing_effect_scope_is_not_complete_input(self):
  self.fixture.host.specs['S']['interactionInventory']['password-visibility'].pop('effectScope');self.fixture.write()
  self.assertTrue(any('effect scope' in g['reason'] for g in audit(*self.args)['gaps']))
 def test_srs_prose_test_title_cannot_replace_jira_case_id(self):
  self.fixture.model['screens'][0]['uiTestCases']=['Test the password field'];self.fixture.write()
  self.assertTrue(any('case IDs' in g['reason'] for g in audit(*self.args)['gaps']))
