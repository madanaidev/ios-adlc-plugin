"""Offline protocol fixtures only; live simulator evidence is validated separately."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from flutter_native import run, verify, validate_result, plan_cases, identity, snapshot, TEMPLATES
from flutter_adapter import sha
from adlc import atomic

class NativeEvidenceTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name);self.repo=self.root/'app';self.evidence=self.root/'evidence';self.evidence.mkdir()
  for folder in ('lib','test_driver','integration_test'):(self.repo/folder).mkdir(parents=True,exist_ok=True)
  (self.repo/'lib/main.dart').write_text('// Synthetic protocol fixture\nvoid main(){}')
  (self.repo/'pubspec.yaml').write_text('name: native_offline_fixture\n');(self.repo/'pubspec.lock').write_text('packages: {}\n')
  (self.repo/'integration_test/native_test.dart').write_text('// Offline only')
  for p in TEMPLATES.glob('*.dart'):shutil.copy2(p,self.repo/'test_driver'/p.name)
  self.device='synthetic-simulator-id';self.runid='b'*32
  self.plan={'schemaVersion':'1.0','cases':[{'name':'synthetic native case','captures':['screen']} ]}
  self.planfile=self.root/'plan.json';atomic(self.planfile,self.plan)
  self.probes=[{'exitCode':0,'stdout':json.dumps([{'id':self.device,'emulator':True,'targetPlatform':'ios'}])},
    {'exitCode':0,'stdout':json.dumps({'devices':{'com.apple.CoreSimulator.SimRuntime.iOS-18-6':[{'udid':self.device,'name':'Synthetic phone','state':'Booted','isAvailable':True}]}})}]
  self.make_result(self.evidence,self.runid)
  self.receipt=self.evidence/'flutter-native-receipt.json'
  for name,p in zip(('devices-before.json','simulator-before.json','devices-after.json','simulator-after.json'),self.probes*2):atomic(self.evidence/name,p)
  atomic(self.evidence/'plan.json',self.plan)
  (self.evidence/'stdout.log').write_text('Synthetic offline log, not a Flutter execution\n');(self.evidence/'stderr.log').write_text('')
  command={'exitCode':0,'argv':['synthetic-flutter','drive','--keep-app-running','--no-pub','--driver=test_driver/adlc_driver.dart','--target=integration_test/native_test.dart','-d',self.device,'--dart-define=ADLC_RUN_ID='+self.runid],
    'stdoutSha256':sha(self.evidence/'stdout.log'),'stderrSha256':sha(self.evidence/'stderr.log')}
  atomic(self.evidence/'command.json',command)
  result=validate_result(self.evidence,self.runid,plan_cases(self.plan))
  self.record={'schemaVersion':'1.0','runtime':'flutter','scope':'experimental-ios-simulator-tests','status':'passed','runId':self.runid,'repository':str(self.repo),
    'target':'integration_test/native_test.dart','device':identity(*self.probes,self.device),'sourceFiles':snapshot(self.repo),'planSha256':sha(self.evidence/'plan.json'),
    'sdk':{},'derivedConfigBefore':{},'derivedConfigAfter':{},'provenance':'Synthetic fixture only',
    'command':command,'probeHashes':{p.name:sha(p) for p in self.evidence.glob('*-before.json')}|{p.name:sha(p) for p in self.evidence.glob('*-after.json')},
    **result,**{k:False for k in ('visualAcceptance','coldRelaunchVerified','backendVerified','lifecycleAcceptance','productionReady')}}
  self.write_receipt()
 def tearDown(self):self.temp.cleanup()
 def write_receipt(self):atomic(self.receipt,self.record)
 def make_result(self,directory,runid):
  Image.new('RGB',(6,12),'blue').save(directory/'screen.png')
  atomic(directory/'driver-result.json',{'schemaVersion':'1.0','runId':runid,'visualAcceptance':False,'storedCaptures':['screen'],
    'framework':{'schemaVersion':'1.0','runId':runid,'results':{'synthetic native case':'passed'},'captures':{'screen':{'caseName':'synthetic native case','kind':'flutter-view',
      'physicalWidth':6,'physicalHeight':12,'pixelRatio':1,'logicalWidth':6,'logicalHeight':12}}}})
 def mutate_result(self,action):
  p=self.evidence/'driver-result.json';d=json.loads(p.read_text());action(d);atomic(p,d)
 def test_valid_protocol_never_confers_release_or_cold_start_acceptance(self):
  r=verify(self.repo,self.receipt);self.assertEqual(r['caseCount'],1)
  for k in ('productionReady','visualAcceptance','lifecycleAcceptance','backendVerified','coldRelaunchVerified'):self.assertIs(r[k],False)
 def test_wrong_nonce_is_stale(self):
  self.mutate_result(lambda d:d.update(runId='c'*32))
  with self.assertRaisesRegex(ValueError,'run identity'):verify(self.repo,self.receipt)
 def test_failed_framework_case_rejected(self):
  self.mutate_result(lambda d:d['framework']['results'].update({'synthetic native case':'failed'}))
  with self.assertRaisesRegex(ValueError,'framework cases'):verify(self.repo,self.receipt)
 def test_missing_framework_case_rejected(self):
  self.mutate_result(lambda d:d['framework'].update(results={}))
  with self.assertRaisesRegex(ValueError,'framework cases'):verify(self.repo,self.receipt)
 def test_extra_test_and_setup_cannot_inflate_count(self):
  self.mutate_result(lambda d:d['framework']['results'].update({'(setUpAll)':'passed'}))
  with self.assertRaisesRegex(ValueError,'framework cases'):verify(self.repo,self.receipt)
 def test_capture_cannot_be_mapped_to_another_case(self):
  self.mutate_result(lambda d:d['framework']['captures']['screen'].update(caseName='other case'))
  with self.assertRaisesRegex(ValueError,'case/kind'):verify(self.repo,self.receipt)
 def test_missing_png_rejected(self):
  (self.evidence/'screen.png').unlink()
  with self.assertRaisesRegex(ValueError,'image files'):verify(self.repo,self.receipt)
 def test_duplicate_storage_capture_rejected(self):
  self.mutate_result(lambda d:d.update(storedCaptures=['screen','screen']))
  with self.assertRaisesRegex(ValueError,'coverage'):verify(self.repo,self.receipt)
 def test_renamed_case_and_missing_capture_cannot_pass(self):
  self.mutate_result(lambda d:d['framework'].update(captures={}))
  with self.assertRaisesRegex(ValueError,'coverage'):verify(self.repo,self.receipt)
 def test_pixel_viewport_mismatch_rejected(self):
  self.mutate_result(lambda d:d['framework']['captures']['screen'].update(physicalWidth=7,logicalWidth=7))
  with self.assertRaisesRegex(ValueError,'PNG pixels'):verify(self.repo,self.receipt)
 def test_nonuniform_density_and_boolean_size_rejected(self):
  for value in (True,float('nan'),0,-1):
   with self.subTest(value=value):
    self.make_result(self.evidence,self.runid);self.mutate_result(lambda d:d['framework']['captures']['screen'].update(physicalWidth=value))
    with self.assertRaisesRegex(ValueError,'viewport'):verify(self.repo,self.receipt)
 def test_tampered_image_rejected(self):
  Image.new('RGB',(6,12),'red').save(self.evidence/'screen.png')
  with self.assertRaisesRegex(ValueError,'hashes changed'):verify(self.repo,self.receipt)
 def test_replaced_driver_rejected(self):
  (self.repo/'test_driver/adlc_driver.dart').write_text('fabricated')
  with self.assertRaisesRegex(ValueError,'stale'):verify(self.repo,self.receipt)
 def test_modified_app_sources_rejected(self):
  (self.repo/'lib/main.dart').write_text('changed')
  with self.assertRaisesRegex(ValueError,'stale'):verify(self.repo,self.receipt)
 def test_log_tampering_rejected(self):
  (self.evidence/'stdout.log').write_text('All tests passed')
  with self.assertRaisesRegex(ValueError,'log changed'):verify(self.repo,self.receipt)
 def test_uninstalling_or_different_device_command_rejected(self):
  self.record['command']['argv'].remove('--keep-app-running');atomic(self.evidence/'command.json',self.record['command']);self.write_receipt()
  with self.assertRaisesRegex(ValueError,'argv'):verify(self.repo,self.receipt)
 def test_host_cannot_impersonate_native(self):
  self.record['scope']='experimental-host-tests';self.write_receipt()
  with self.assertRaisesRegex(ValueError,'scope'):verify(self.repo,self.receipt)
 def test_acceptance_escalation_rejected(self):
  self.record['productionReady']=True;self.write_receipt()
  with self.assertRaisesRegex(ValueError,'productionReady'):verify(self.repo,self.receipt)
 def test_discovery_rejects_shutdown_android_and_unavailable_devices(self):
  for field,value in [('state','Shutdown'),('isAvailable',False)]:
   p=copy.deepcopy(self.probes);d=json.loads(p[1]['stdout']);next(iter(d['devices'].values()))[0][field]=value;p[1]['stdout']=json.dumps(d)
   with self.assertRaisesRegex(ValueError,'booted'):identity(*p,self.device)
  p=copy.deepcopy(self.probes);p[0]['stdout']=json.dumps([{'id':self.device,'emulator':True,'targetPlatform':'android-arm64'}])
  with self.assertRaisesRegex(ValueError,'iOS simulator'):identity(*p,self.device)
 def test_plan_refuses_duplicate_cases_and_traversal_capture_names(self):
  for cases in ([self.plan['cases'][0],self.plan['cases'][0]],[{'name':'case','captures':['../outside']}],[{'name':'case','captures':[]}]):
   with self.assertRaises(ValueError):plan_cases({'schemaVersion':'1.0','cases':cases})
 def test_changed_probe_cannot_reassign_identity(self):
  atomic(self.evidence/'devices-after.json',{'exitCode':0,'stdout':'[]'})
  with self.assertRaisesRegex(ValueError,'probe changed'):verify(self.repo,self.receipt)
 def test_derived_config_changes_do_not_hide_authored_input_changes(self):
  folder=self.repo/'ios/Flutter';folder.mkdir(parents=True);(folder/'Generated.xcconfig').write_text('SDK generated')
  self.assertEqual(snapshot(self.repo),self.record['sourceFiles'])
  (folder/'Authored.xcconfig').write_text('authored')
  self.assertNotEqual(snapshot(self.repo),self.record['sourceFiles'])
 def test_runner_failure_preserves_logs_without_success_receipt(self):
  with patch('flutter_native.shutil.which',return_value='/synthetic/flutter'),patch('flutter_native.sdk_info',return_value={}),patch('flutter_native.probe',side_effect=lambda argv:self.probes[0] if 'devices' in argv and '--machine' in argv else self.probes[1]),patch('flutter_native.run_logged',return_value=1):
   with self.assertRaisesRegex(ValueError,'evidence retained'):run(self.repo,self.root/'failed-output',self.device,'integration_test/native_test.dart',self.planfile)
  outputs=list((self.root/'failed-output').iterdir());self.assertEqual(len(outputs),1)
  self.assertTrue((outputs[0]/'command.json').is_file());self.assertFalse((outputs[0]/'flutter-native-receipt.json').exists())
