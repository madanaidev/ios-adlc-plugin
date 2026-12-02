"""Synthetic offline audit fixtures; no Flutter/native execution is claimed here."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from flutter_behavior_audit import audit, prepare
from flutter_adapter import sha, source_snapshot, parse_test_events
from interaction_contract import FEATURES
from interaction_fixture import fixture

class BehaviorAuditTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
  self.imported=self.root/'import';views=self.imported/'evidence/views';views.mkdir(parents=True)
  self.repo=self.root/'catalog';(self.repo/'lib').mkdir(parents=True);(self.repo/'test').mkdir()
  (self.repo/'lib/main.dart').write_text('void main() {} // synthetic fixture')
  (self.repo/'pubspec.yaml').write_text('name: synthetic_fixture\n');(self.repo/'pubspec.lock').write_text('packages: {}\n')
  (self.repo/'test/controls_test.dart').write_text('// Synthetic protocol fixture; not executable test evidence\n')
  self.logs=self.root/'evidence';self.logs.mkdir();self.receipt=self.logs/'receipt.json';self.packet=self.root/'packet.json'
  self.configure('password-visibility')
 def configure(self,feature):
  views=self.imported/'evidence/views'
  self.specs,self.stories=fixture([feature])
  nodes=[{'id':'1:'+str(i+2),'name':c['id'],'type':'FRAME','role':c['role'],'box':{'x':0,'y':0,'w':10,'h':10}} for i,c in enumerate(self.specs['S']['components'])]
  self.tree={'id':'1:1','name':'Account form','type':'FRAME','box':{'x':0,'y':0,'w':100,'h':100},'children':nodes}
  self.write_import()
  source=views/'1-1.json';ref=views/'1-1.png'
  self.data={'schemaVersion':'1.0','screenSpecifications':self.specs,'stories':self.stories,
   'sourceBindings':{'S':{'figmaNodeId':'1:1','sourceSha256':sha(source),'referenceSha256':sha(ref),
                        'componentNodes':{c['id']:[nodes[i]['id']] for i,c in enumerate(self.specs['S']['components'])}}},'testBindings':[]}
  self.specs['S']['interactionInventory'][feature]['effectScope']='session-local'
  self.events=[{'type':'start','protocolVersion':'0.1.1'},{'type':'suite','suite':{'id':0,'path':str(self.repo/'test/controls_test.dart')}}]
  for kind in ('unit','ui'):
   for case in self.stories['P']['testSubtasks'][kind]:
    name=case['automationName'];tid=len(self.data['testBindings'])+1
    self.data['testBindings'].append({'caseId':case['caseId'],'kind':kind,'testId':'test/controls_test.dart::'+name})
    self.events.extend([{'type':'testStart','test':{'id':tid,'suiteID':0,'name':name}},
                        {'type':'testDone','testID':tid,'result':'success','hidden':False,'skipped':False}])
  self.events.append({'type':'done','success':True});self.write_receipt();self.write_packet()
 def tearDown(self):self.temp.cleanup()
 def write_import(self):
  views=self.imported/'evidence/views';(views/'1-1.json').write_text(json.dumps({'nodeId':'1:1','tree':self.tree}))
  Image.new('RGB',(100,100),'white').save(views/'1-1.png')
  (self.imported/'design-model.json').write_text(json.dumps({'screens':[{'id':'S','figmaNodeId':'1:1','name':'Account form'}]}))
  (self.imported/'import-receipt.json').write_text(json.dumps({'archiveSha256':'a'*64,'files':{'views/'+f.name:sha(f) for f in views.iterdir()}}))
 def write_packet(self):self.packet.write_text(json.dumps(self.data))
 def write_receipt(self):
  stdout=self.logs/'tests.jsonl';stdout.write_text('\n'.join(json.dumps(e) for e in self.events)+'\n')
  stderr=self.logs/'stderr.log';stderr.write_text('')
  expected=[r['testId'] for r in self.data['testBindings']]
  receipt={'schemaVersion':'1.0','runtime':'flutter','target':'host','scope':'experimental-host-tests','status':'passed',
   'productionReady':False,'lifecycleAcceptance':False,'repository':str(self.repo),'sourceFiles':source_snapshot(self.repo),
   'sdk':{'frameworkVersion':'offline-fixture','dartSdkVersion':'offline-fixture','frameworkRevision':'offline-fixture'},
   'expectedTestIds':expected,'tests':parse_test_events(stdout,self.repo,expected),
   'command':{'argv':['synthetic-flutter','test','--no-pub','--machine','test/controls_test.dart'],'exitCode':0,'stdout':str(stdout),'stdoutSha256':sha(stdout),'stderr':str(stderr),'stderrSha256':sha(stderr)}}
  self.receipt.write_text(json.dumps(receipt))
 def run_audit(self):
  self.write_packet();return audit(self.imported,self.repo,self.packet,self.receipt)
 def test_all_mappings_bound_but_never_native_or_release(self):
  r=self.run_audit();self.assertEqual(r['interactionCaseCount'],10)
  for k in ('productionReady','visualAcceptance','nativeVerified','lifecycleAcceptance'):self.assertIs(r[k],False)
 def test_missing_imported_screen_rejected(self):
  self.data['sourceBindings']={}
  with self.assertRaisesRegex(ValueError,'Every imported'):self.run_audit()
 def test_missing_component_source_binding_rejected(self):
  self.data['sourceBindings']['S']['componentNodes']={}
  with self.assertRaisesRegex(ValueError,'Every specification'):self.run_audit()
 def test_wrong_source_node_rejected(self):
  self.data['sourceBindings']['S']['componentNodes']['COMP-password-visibility']=['other']
  with self.assertRaisesRegex(ValueError,'source nodes'):self.run_audit()
 def test_stale_reference_rejected(self):
  self.data['sourceBindings']['S']['referenceSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'Stale source'):self.run_audit()
 def test_missing_scenario_rejected(self):
  del self.specs['S']['interactionInventory']['password-visibility']['scenarios']['preserve-value-focus']
  with self.assertRaisesRegex(ValueError,'scenario coverage'):self.run_audit()
 def test_one_test_cannot_cover_multiple_case_ids(self):
  self.data['testBindings'][1]['testId']=self.data['testBindings'][0]['testId']
  with self.assertRaisesRegex(ValueError,'aliased executable'):self.run_audit()
 def test_missing_executed_mapping_rejected(self):
  self.data['testBindings'].pop()
  with self.assertRaisesRegex(ValueError,'coverage is incomplete'):self.run_audit()
 def test_unexecuted_test_name_rejected(self):
  self.data['testBindings'][0]['testId']='test/controls_test.dart::never executed'
  with self.assertRaisesRegex(ValueError,'not executed'):self.run_audit()
 def test_changed_app_or_test_sources_invalidate_receipt(self):
  (self.repo/'lib/main.dart').write_text('changed')
  with self.assertRaisesRegex(ValueError,'stale'):self.run_audit()
 def test_tampered_machine_log_rejected(self):
  with (self.logs/'tests.jsonl').open('a') as f:f.write('forged\n')
  with self.assertRaisesRegex(ValueError,'log missing'):self.run_audit()
 def test_claimed_receipt_totals_cannot_replace_events(self):
  r=json.loads(self.receipt.read_text());r['tests'].pop();self.receipt.write_text(json.dumps(r))
  with self.assertRaisesRegex(ValueError,'differ from re-read'):self.run_audit()
 def test_host_receipt_cannot_claim_native_target(self):
  r=json.loads(self.receipt.read_text());r['target']='ios';self.receipt.write_text(json.dumps(r))
  with self.assertRaisesRegex(ValueError,'scoped Flutter host'):self.run_audit()
 def test_scopes_need_platform_or_provider_evidence(self):
  for scope in ('durable-local','remote','native-permission'):
   with self.subTest(scope=scope):
    self.specs['S']['interactionInventory']['password-visibility']['effectScope']=scope
    r=self.run_audit();self.assertEqual(r['status'],'needs-native-or-integration-evidence');self.assertTrue(r['gaps'])
 def test_unknown_scope_rejected(self):
  self.specs['S']['interactionInventory']['password-visibility']['effectScope']='unknown'
  with self.assertRaisesRegex(ValueError,'effectScope'):self.run_audit()
 def test_exported_control_cannot_be_omitted_by_normalization(self):
  specs,stories=fixture();self.data['screenSpecifications']=specs;self.data['stories']=stories;self.data['testBindings']=[]
  self.data['sourceBindings']['S']['componentNodes']={'COMP-static':['1:1']}
  with self.assertRaisesRegex(ValueError,'Observed source interaction omitted'):self.run_audit()
 def test_draft_is_unresolved_and_does_not_mutate_input(self):
  before=copy.deepcopy(self.specs);d=prepare(self.imported,self.specs)
  self.assertEqual(self.specs,before);self.assertIsNone(d['screenSpecifications']['S']['interactionInventory']['password-visibility']['applicable'])
  self.assertEqual(d['testBindings'],[])
 def test_cli_draft_refuses_to_overwrite(self):
  source=self.root/'specs.json';source.write_text(json.dumps(self.specs));out=self.root/'draft.json';out.write_text('keep')
  command=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'behavior-draft','--import-root',str(self.imported),'--specs',str(source),'--out',str(out)]
  r=subprocess.run(command,capture_output=True,text=True);self.assertNotEqual(r.returncode,0);self.assertEqual(out.read_text(),'keep')
 def test_second_domain_and_names_need_no_app_specific_logic(self):
  self.data['screenSpecifications']['LIBRARY']=self.data['screenSpecifications'].pop('S')
  self.data['sourceBindings']['LIBRARY']=self.data['sourceBindings'].pop('S')
  model=self.imported/'design-model.json';d=json.loads(model.read_text());d['screens'][0].update(id='LIBRARY',name='Rare book archive');model.write_text(json.dumps(d))
  for kind in ('unit','ui'):
   for case in self.stories['P']['testSubtasks'][kind]:case['screenIds']=['LIBRARY']
  self.assertEqual(self.run_audit()['screenCount'],1)

 def test_every_supported_interaction_uses_the_same_audit_path(self):
  for feature,(_,scenarios) in FEATURES.items():
   with self.subTest(feature=feature):
    self.configure(feature)
    r=self.run_audit();self.assertEqual(r['interactionCaseCount'],2*len(scenarios))
    self.assertEqual(r['status'],'host-coverage-verified')
 def test_cli_remote_scope_returns_blocking_exit_and_writes_gaps(self):
  self.specs['S']['interactionInventory']['password-visibility']['effectScope']='remote';self.write_packet()
  out=self.root/'audit.json'
  cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'behavior-audit',
       '--import-root',str(self.imported),'--repository',str(self.repo),'--packet',str(self.packet),'--receipt',str(self.receipt),'--out',str(out)]
  r=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(r.returncode,2,r.stderr)
  self.assertFalse(json.loads(out.read_text())['productionReady'])
 def test_receipt_log_cannot_escape_evidence_directory(self):
  outside=self.root/'outside.jsonl';outside.write_bytes((self.logs/'tests.jsonl').read_bytes())
  r=json.loads(self.receipt.read_text());r['command']['stdout']=str(outside);self.receipt.write_text(json.dumps(r))
  with self.assertRaisesRegex(ValueError,'escaped'):self.run_audit()

 def test_incidental_unplanned_test_cannot_replace_expected_case(self):
  r=json.loads(self.receipt.read_text());r['expectedTestIds'].pop(0);self.receipt.write_text(json.dumps(r))
  with self.assertRaisesRegex(ValueError,'as an expected case'):self.run_audit()
