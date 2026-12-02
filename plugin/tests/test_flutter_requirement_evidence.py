"""Offline end-to-end protocol fixtures, never simulator or product acceptance."""
import copy
import json
import unittest
from pathlib import Path
import test_flutter_behavior_audit as host_fixture
import test_flutter_native as native_fixture
from flutter_adapter import sha
from flutter_native import validate_result, plan_cases, snapshot
from flutter_requirement_evidence import audit
from adlc import atomic


class RequirementEvidenceTests(unittest.TestCase):
 def setUp(self):
  self.host = host_fixture.BehaviorAuditTests(); self.host.setUp()
  self.device = native_fixture.NativeEvidenceTests(); self.device.setUp()
  h, n = self.host, self.device
  self.feature=getattr(self,'feature','password-visibility');h.configure(self.feature)
  # Put native fixture sources into the same synthetic host repository.
  import shutil
  for folder in ('test_driver', 'integration_test'):
   shutil.copytree(n.repo/folder, h.repo/folder)
  n.repo = h.repo; n.record['repository'] = str(h.repo)
  self.requirements = h.root/'requirements.json'; self.srs = h.root/'srs.json'; self.bindings = h.root/'native-bindings.json'
  self.req = {'schemaVersion':'1.0','requirements':[{'id':'FR-PASSWORD','type':'functional','statement':'Password visibility preserves the typed value.',
   'source':{'kind':'observed','figmaNodeId':'1:2'},'screens':['S'],'acceptanceCriteria':[c['interactionAssertions'][self.feature][scenario] for c,scenario in zip(h.stories['P']['testSubtasks']['ui'], h.specs['S']['interactionInventory'][self.feature]['scenarios'])]}], 'openQuestions':[]}
  self.model = {'schemaVersion':'1.0','screens':[{'screenId':'S','requirementIds':['FR-PASSWORD'],
   **{k:'Synthetic screen specification' for k in ('purpose','layout')},
   **{k:['Explicit synthetic specification'] for k in ('interactions','navigation','states','validation','accessibility','dataContracts')},
   **{kind+'TestCases':[c['caseId'] for c in h.stories['P']['testSubtasks'][kind]] for kind in ('unit','ui')}}],
   'openQuestions':[],'decisions':['Synthetic protocol fixture, no app behavior acceptance']}
  names = [c['caseId'] for c in h.stories['P']['testSubtasks']['ui']]
  n.plan = {'schemaVersion':'1.0','cases':[{'name':name,'captures':['capture-'+str(i)]} for i,name in enumerate(names)]}
  from PIL import Image
  (n.evidence/'screen.png').unlink()
  captures = {}
  for i,name in enumerate(names):
   capture='capture-'+str(i); Image.new('RGB',(6,12),'blue').save(n.evidence/(capture+'.png'))
   captures[capture]={'caseName':name,'kind':'flutter-view','physicalWidth':6,'physicalHeight':12,'logicalWidth':6,'logicalHeight':12,'pixelRatio':1}
  atomic(n.evidence/'driver-result.json',{'schemaVersion':'1.0','runId':n.runid,'visualAcceptance':False,'storedCaptures':list(captures),
   'framework':{'schemaVersion':'1.0','runId':n.runid,'results':{name:'passed' for name in names},'captures':captures}})
  atomic(n.evidence/'plan.json',n.plan)
  n.record.update(validate_result(n.evidence,n.runid,plan_cases(n.plan)))
  n.record.update(sourceFiles=snapshot(h.repo),planSha256=sha(n.evidence/'plan.json')); n.write_receipt();h.write_receipt()
  self.data = {'schemaVersion':'1.0','mappings':[{'requirementId':'FR-PASSWORD','acceptanceCriterion':self.req['requirements'][0]['acceptanceCriteria'][i],
   'uiCaseId':name,'nativeCaseName':name,'captures':['capture-'+str(i)]} for i,name in enumerate(names)]}
  self.write()
 def tearDown(self): self.host.tearDown();self.device.tearDown()
 def write(self):
  atomic(self.requirements,self.req);atomic(self.srs,self.model);self.host.write_packet()
  self.data.update(packetSha256=sha(self.host.packet),requirementsSha256=sha(self.requirements),srsModelSha256=sha(self.srs));atomic(self.bindings,self.data)
 def run_audit(self):
  self.write();h=self.host
  return audit(h.imported,h.repo,h.packet,h.receipt,self.device.receipt,self.requirements,self.srs,self.bindings)
 def test_real_readers_connect_host_native_sources_and_srs(self):
  r=self.run_audit();self.assertEqual(r['status'],'native-requirement-mappings-verified');self.assertEqual(r['mappedNativeCaseCount'],5)
  self.assertEqual(r['mappings'][0]['jiraStoryId'],'P');self.assertEqual(len(r['mappings'][0]['hostUnitCases']),1)
  self.assertIn('test/controls_test.dart::',r['mappings'][0]['hostUiTestId'])
  for key in ('semanticOracleAcceptance','productionReady','visualAcceptance','backendVerified','coldRelaunchVerified'):self.assertIs(r[key],False)
 def test_missing_mapping_is_open_gap(self):
  self.data['mappings'].pop();r=self.run_audit();self.assertEqual(r['status'],'needs-requirement-evidence');self.assertFalse(r['nativeScenarioMappingsVerified'])
 def test_alias_native_case_rejected(self):
  self.data['mappings'][1]['nativeCaseName']=self.data['mappings'][0]['nativeCaseName']
  with self.assertRaisesRegex(ValueError,'aliased'):self.run_audit()
 def test_unknown_native_case_rejected(self):
  self.data['mappings'][0]['nativeCaseName']='never executed'
  with self.assertRaisesRegex(ValueError,'unexecuted'):self.run_audit()
 def test_other_case_capture_rejected(self):
  self.data['mappings'][0]['captures']=['capture-1']
  with self.assertRaisesRegex(ValueError,'captures'):self.run_audit()
 def test_requirement_wrong_screen_rejected(self):
  self.req['requirements'][0]['screens']=['OTHER']
  with self.assertRaisesRegex(ValueError,'screen/acceptance'):self.run_audit()
 def test_oracle_text_must_be_exact_criterion(self):
  self.data['mappings'][0]['acceptanceCriterion']='Invented assertion'
  with self.assertRaisesRegex(ValueError,'criterion'):self.run_audit()
 def test_source_node_must_be_in_feature(self):
  self.req['requirements'][0]['source']['figmaNodeId']='1:1'
  with self.assertRaisesRegex(ValueError,'source node'):self.run_audit()
 def test_stale_requirement_hash_rejected(self):
  self.requirements.write_text(self.requirements.read_text()+'\n')
  h=self.host
  with self.assertRaisesRegex(ValueError,'hash bindings'):audit(h.imported,h.repo,h.packet,h.receipt,self.device.receipt,self.requirements,self.srs,self.bindings)
 def test_srs_case_omission_rejected(self):
  self.model['screens'][0]['unitTestCases'].pop()
  with self.assertRaisesRegex(ValueError,'every interaction'):self.run_audit()
 def test_srs_screen_omission_rejected(self):
  self.model['screens'][0]['screenId']='OTHER'
  with self.assertRaisesRegex(ValueError,'SRS screen'):self.run_audit()
 def test_duplicate_requirements_rejected(self):
  self.req['requirements'].append(copy.deepcopy(self.req['requirements'][0]))
  with self.assertRaisesRegex(ValueError,'unique requirement'):self.run_audit()
 def test_assumed_source_remains_open(self):
  self.req['requirements'][0]['source']['kind']='assumed';self.assertEqual(self.run_audit()['status'],'needs-requirement-evidence')
 def test_uncovered_criterion_stays_open(self):
  self.req['requirements'][0]['acceptanceCriteria'].append('Cold relaunch restores the state.')
  self.assertTrue(any(g.get('acceptanceCriterion')=='Cold relaunch restores the state.' for g in self.run_audit()['gaps']))
 def test_durable_effect_not_closed_by_mapping(self):
  self.host.specs['S']['interactionInventory'][self.feature]['effectScope']='durable-local'
  r=self.run_audit();self.assertEqual(r['status'],'needs-requirement-evidence');self.assertTrue(any(g.get('scope')=='durable-local' for g in r['gaps']))
 def test_srs_open_questions_stay_open(self):
  self.model['openQuestions']=['Which account owns this value?'];self.assertEqual(self.run_audit()['status'],'needs-requirement-evidence')
 def test_tampered_native_log_re_read(self):
  (self.device.evidence/'stdout.log').write_text('fabricated')
  with self.assertRaisesRegex(ValueError,'log changed'):self.run_audit()
 def test_tampered_host_log_re_read(self):
  (self.host.logs/'tests.jsonl').write_text('{}')
  with self.assertRaisesRegex(ValueError,'log missing'):self.run_audit()

 def test_criterion_cannot_be_reassigned_to_another_scenario(self):
  self.data['mappings'][0]['acceptanceCriterion']=self.req['requirements'][0]['acceptanceCriteria'][1]
  with self.assertRaisesRegex(ValueError,'scenario oracle'):self.run_audit()
 def test_extra_srs_cases_are_reported_as_unsupported(self):
  self.model['screens'][0]['uiTestCases'].append('ui-tab-navigation')
  r=self.run_audit();self.assertEqual(r['status'],'needs-requirement-evidence');self.assertTrue(any(g.get('caseId')=='ui-tab-navigation' for g in r['gaps']))

 def test_all_six_interaction_families_use_the_same_mapping_engine(self):
  from interaction_contract import FEATURES
  for feature in FEATURES:
   with self.subTest(feature=feature):
    fixture=RequirementEvidenceTests();fixture.feature=feature;fixture.setUp()
    try:
     result=fixture.run_audit()
     self.assertEqual(result['status'],'native-requirement-mappings-verified')
     self.assertEqual(result['mappedNativeCaseCount'],len(FEATURES[feature][1]))
    finally:fixture.tearDown()
 def test_cli_requirements_gap_returns_nonzero_and_saves_report(self):
  import subprocess,sys
  self.data['mappings'].pop();self.write();h=self.host;out=h.root/'audit.json'
  cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'native-requirements-audit']
  for key,value in {'import-root':h.imported,'repository':h.repo,'packet':h.packet,'host-receipt':h.receipt,'native-receipt':self.device.receipt,
   'requirements':self.requirements,'srs-model':self.srs,'bindings':self.bindings,'out':out}.items():cmd.extend(['--'+key,str(value)])
  result=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(result.returncode,2,result.stderr)
  self.assertFalse(json.loads(out.read_text())['productionReady'])
