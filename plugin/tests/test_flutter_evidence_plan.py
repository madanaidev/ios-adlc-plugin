"""Synthetic planning/file contracts; no new native or visual approval."""
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
from PIL import Image
import test_flutter_requirement_evidence as fixtures
from adlc import atomic
from flutter_adapter import sha
from flutter_evidence_plan import draft,write_draft,audit_references
from flutter_evidence_inputs import audit as input_audit


class EvidencePlanTests(unittest.TestCase):
 def setUp(self):
  self.f=fixtures.RequirementEvidenceTests();self.f.setUp();f=self.f
  self.specs=f.host.root/'specs.json';self.stories=f.host.root/'stories.json'
  atomic(self.specs,f.host.specs);atomic(self.stories,f.host.stories)
  self.documents=draft(f.host.imported,f.requirements,f.srs,self.specs,self.stories,100,100)
  self.planfile=f.host.root/'scroll.json';self.references=f.host.root/'references';self.references.mkdir()
  self.plan=self.documents['scroll-reference-plan.json'];self.write_plan()
 def tearDown(self):self.f.tearDown()
 def write_plan(self):atomic(self.planfile,self.plan)
 def audit(self):self.write_plan();return audit_references(self.f.host.imported,self.planfile,self.references)
 def complete(self):
  state=self.plan['screens']['S']['states'][0];state.update(fixedNodeIds=[],sourceNodeIds=['1:1','1:2'],nativeCaptureName='capture')
  Image.new('RGB',(100,100),'red').save(self.references/'state.png');state['reference']={'path':'state.png','sha256':sha(self.references/'state.png')}
 def test_historical_inventory_approval_is_not_migrated(self):
  p=self.documents['behavior-packet-draft.json'];self.assertIsNone(p['screenSpecifications']['S']['interactionInventory']['password-visibility']['applicable'])
  self.assertEqual(p['testBindings'],[]);self.assertEqual(p['sourceBindings']['S']['componentNodes']['COMP-password-visibility'],[])
  self.assertEqual(self.f.host.specs['S']['interactionInventory']['password-visibility']['applicable'],True)
 def test_candidate_oracles_do_not_create_executable_bindings(self):
  r=self.documents['reconciliation.json'];self.assertFalse(r['implementationApproved'])
  self.assertIsNone(r['criterionCandidates'][0]['hostTestId']);self.assertIsNone(r['criterionCandidates'][0]['nativeCaseName'])
 def test_no_fuzzy_criterion_match(self):
  self.f.req['requirements'][0]['acceptanceCriteria'][0]+=' altered';self.f.write()
  d=draft(self.f.host.imported,self.f.requirements,self.f.srs,self.specs,self.stories,100,100)
  self.assertEqual(d['reconciliation.json']['criterionCandidates'][0]['exactTextCandidates'],[])
 def test_draft_refuses_existing_directory(self):
  with self.assertRaisesRegex(ValueError,'Preserve existing'):write_draft(self.references,self.documents)
 def test_input_audit_does_not_accept_new_draft_as_approved(self):
  p=self.f.host.root/'packet-draft.json';atomic(p,self.documents['behavior-packet-draft.json'])
  r=input_audit(self.f.host.imported,self.f.requirements,self.f.srs,p);self.assertFalse(r['inputChecksComplete'])
 def test_unresolved_scroll_draft_has_explicit_gaps(self):
  r=self.audit();self.assertEqual(r['status'],'needs-scroll-reference-evidence');self.assertFalse(r['referenceContractsComplete']);self.assertGreaterEqual(len(r['gaps']),4)
 def test_filled_contract_still_needs_independent_runtime_review(self):
  self.complete();r=self.audit();self.assertTrue(r['referenceContractsComplete']);self.assertEqual(r['status'],'needs-independent-reference-and-runtime-review')
  for k in ('runtimeStateVerified','visualAcceptance','productionReady'):self.assertFalse(r[k])
 def test_changed_plan_source_rejected(self):
  self.plan['screens']['S']['sourceSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'Stale scroll'):self.audit()
 def test_import_model_changed_rejected(self):
  self.plan['importModelSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'import identity'):self.audit()
 def test_unknown_fixed_node_rejected(self):
  self.complete();self.plan['screens']['S']['states'][0]['fixedNodeIds']=['unknown']
  with self.assertRaisesRegex(ValueError,'Unknown fixed'):self.audit()
 def test_changed_viewport_reference_rejected(self):
  self.complete();Image.new('RGB',(100,100),'blue').save(self.references/'state.png')
  with self.assertRaisesRegex(ValueError,'reference changed'):self.audit()
 def test_reference_escape_rejected(self):
  self.complete();self.plan['screens']['S']['states'][0]['reference']['path']='../requirements.json'
  with self.assertRaisesRegex(ValueError,'escapes explicit'):self.audit()
 def test_wrong_reference_density_rejected(self):
  self.complete();Image.new('RGB',(200,100),'blue').save(self.references/'state.png');self.plan['screens']['S']['states'][0]['reference']['sha256']=sha(self.references/'state.png')
  with self.assertRaisesRegex(ValueError,'viewport density'):self.audit()
 def test_offset_outside_content_rejected(self):
  self.plan['screens']['S']['states'][0]['contentOffsetY']=1
  with self.assertRaisesRegex(ValueError,'offset escapes'):self.audit()
 def test_undeclared_source_nodes_remain_gaps(self):
  self.complete();self.plan['screens']['S']['states'][0]['sourceNodeIds']=['1:1'];self.assertFalse(self.audit()['referenceContractsComplete'])
 def test_two_state_names_are_not_scroll_measurements(self):
  self.f.host.tree['box']['h']=200;self.f.host.write_import();Image.new('RGB',(100,200),'white').save(self.f.host.imported/'evidence/views/1-1.png');self.refresh_reference_hash()
  from flutter_design_readiness import inspect
  r=inspect(self.f.host.imported);self.plan['importModelSha256']=r['importModelSha256'];self.plan['screens']['S']['sourceSha256']=r['screens'][0]['source']['sha256'];self.plan['screens']['S']['referenceSha256']=r['screens'][0]['reference']['sha256']
  self.complete();a=self.plan['screens']['S']['states'][0];b=copy.deepcopy(a);b.update(id='bottom',nativeCaptureName='bottom');self.plan['screens']['S']['states'].append(b)
  self.assertTrue(any('endpoints' in g['reason'] for g in self.audit()['gaps']))
 def test_duplicate_capture_across_states_rejected(self):
  self.complete();b=copy.deepcopy(self.plan['screens']['S']['states'][0]);b['id']='other';self.plan['screens']['S']['states'].append(b)
  with self.assertRaisesRegex(ValueError,'Distinct native captures'):self.audit()
 def test_cli_draft_remains_exit_two(self):
  out=self.f.host.root/'draft';cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'evidence-plan-draft']
  for k,v in {'import-root':self.f.host.imported,'requirements':self.f.requirements,'srs-model':self.f.srs,'specs':self.specs,'stories':self.stories,'output':out,'viewport-width':100,'viewport-height':100}.items():cmd.extend(['--'+k,str(v)])
  result=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(result.returncode,2,result.stderr);self.assertTrue((out/'behavior-packet-draft.json').is_file())

 def test_duplicate_spec_components_rejected(self):
  s=copy.deepcopy(self.f.host.specs);s['S']['components'].append(copy.deepcopy(s['S']['components'][0]));atomic(self.specs,s)
  with self.assertRaisesRegex(ValueError,'Distinct specification'):draft(self.f.host.imported,self.f.requirements,self.f.srs,self.specs,self.stories,100,100)
 def test_imported_reference_geometry_is_checked(self):
  Image.new('RGB',(100,50),'white').save(self.f.host.imported/'evidence/views/1-1.png');self.refresh_reference_hash()
  with self.assertRaisesRegex(ValueError,'reference geometry'):draft(self.f.host.imported,self.f.requirements,self.f.srs,self.specs,self.stories,100,100)
 def test_nonfinite_offsets_rejected(self):
  self.plan['screens']['S']['states'][0]['contentOffsetY']=float('nan')
  with self.assertRaisesRegex(ValueError,'offset escapes'):self.audit()
 def test_safe_capture_identifiers_required(self):
  self.plan['screens']['S']['states'][0]['nativeCaptureName']='../../fake'
  with self.assertRaises(ValueError):self.audit()

 def refresh_reference_hash(self):
  path=self.f.host.imported/'import-receipt.json';data=json.loads(path.read_text());data['files']['views/1-1.png']=sha(self.f.host.imported/'evidence/views/1-1.png');atomic(path,data)
