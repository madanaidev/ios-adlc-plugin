"""Synthetic source/capture protocol fixtures; not live design acceptance."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from PIL import Image
import test_flutter_native as native_fixture
from flutter_adapter import sha
from flutter_native_visual import audit
from adlc import atomic


class NativeVisualTests(unittest.TestCase):
 def setUp(self):
  self.native=native_fixture.NativeEvidenceTests();self.native.setUp();n=self.native
  self.root=n.root/'import';self.views=self.root/'evidence/views';self.views.mkdir(parents=True)
  self.tree={'id':'1:1','name':'Full screen','type':'FRAME','box':{'x':0,'y':0,'w':6,'h':12},'children':[
   {'id':'1:2','name':'Bottom navigation','type':'FRAME','role':'tab-bar','box':{'x':0,'y':10,'w':6,'h':2}},
   {'id':'1:3','name':'Background panel','type':'RECTANGLE','box':{'x':0,'y':0,'w':6,'h':10}}]}
  Image.new('RGB',(6,12),'white').save(self.views/'1-1.png');self.write_import()
  self.bindings=n.root/'visual.json';self.data={'schemaVersion':'1.0','nativeReceiptSha256':sha(n.receipt),'screens':{'S':{
   'figmaNodeId':'1:1','sourceSha256':sha(self.views/'1-1.json'),'referenceSha256':sha(self.views/'1-1.png'),
   'captureName':'screen','channelTolerance':0,'maxMismatchFraction':0.01}}};self.write()
 def tearDown(self):self.native.tearDown()
 def write_import(self):
  atomic(self.views/'1-1.json',{'nodeId':'1:1','tree':self.tree})
  atomic(self.root/'design-model.json',{'screens':[{'id':'S','name':'Synthetic fixture','figmaNodeId':'1:1'}]})
  atomic(self.root/'import-receipt.json',{'archiveSha256':'a'*64,'files':{'views/'+p.name:sha(p) for p in self.views.iterdir()}})
 def write(self):atomic(self.bindings,self.data)
 def run_audit(self):
  self.write();return audit(self.root,self.native.repo,self.native.receipt,self.bindings)
 def test_background_and_tabbar_compared_even_without_text_or_assets(self):
  r=self.run_audit();self.assertEqual(r['status'],'visual-mismatch-or-source-gap')
  self.assertEqual({x['nodeId'] for x in r['screens'][0]['regions']},{'1:1','1:2','1:3'})
  self.assertTrue(any(g['nodeId']=='1:2' for g in r['gaps']));self.assertFalse(r['visualAcceptance'])
 def test_permissive_threshold_cannot_grant_acceptance(self):
  self.data['screens']['S']['maxMismatchFraction']=1
  r=self.run_audit();self.assertEqual(r['status'],'needs-independent-visual-review');self.assertFalse(r['visualAcceptance']);self.assertFalse(r['productionReady'])
 def test_missing_screen_binding_rejected(self):
  self.data['screens']={}
  with self.assertRaisesRegex(ValueError,'Every imported screen'):self.run_audit()
 def test_stale_reference_binding_rejected(self):
  self.data['screens']['S']['referenceSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'Stale visual'):self.run_audit()
 def test_stale_native_receipt_binding_rejected(self):
  self.data['nativeReceiptSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'current native receipt'):self.run_audit()
 def test_unknown_capture_rejected(self):
  self.data['screens']['S']['captureName']='unregistered'
  with self.assertRaisesRegex(ValueError,'native screen capture'):self.run_audit()
 def test_unreceipted_actual_image_cannot_replace_capture(self):
  Image.new('RGB',(6,12),'red').save(self.native.evidence/'screen.png')
  with self.assertRaisesRegex(ValueError,'hashes changed'):self.run_audit()
 def test_threshold_nan_bool_and_out_of_range_rejected(self):
  for key,value in [('channelTolerance',True),('channelTolerance',33),('maxMismatchFraction',float('nan')),('maxMismatchFraction',True),('maxMismatchFraction',-1)]:
   with self.subTest(key=key,value=value):
    old=self.data['screens']['S'][key];self.data['screens']['S'][key]=value
    with self.assertRaisesRegex(ValueError,'thresholds'):self.run_audit()
    self.data['screens']['S'][key]=old
 def test_escaped_node_is_not_silently_clipped(self):
  self.tree['children'][0]['box']['y']=11;self.write_import();self.data['screens']['S']['sourceSha256']=sha(self.views/'1-1.json')
  with self.assertRaisesRegex(ValueError,'escapes viewport'):self.run_audit()
 def test_duplicate_node_ids_rejected(self):
  self.tree['children'][1]['id']='1:2';self.write_import();self.data['screens']['S']['sourceSha256']=sha(self.views/'1-1.json')
  with self.assertRaisesRegex(ValueError,'Ambiguous visual'):self.run_audit()
 def test_wrong_viewport_is_not_resized_to_fit(self):
  self.tree['box']['w']=5;self.write_import();self.data['screens']['S']['sourceSha256']=sha(self.views/'1-1.json')
  Image.new('RGB',(5,12),'white').save(self.views/'1-1.png');self.write_import();self.data['screens']['S']['referenceSha256']=sha(self.views/'1-1.png')
  r=self.run_audit();self.assertEqual(r['blockedScreenCount'],1);self.assertEqual(r['comparedScreenCount'],0)
  self.assertEqual(r['screens'][0]['comparisonStatus'],'blocked-viewport');self.assertEqual(r['screens'][0]['regions'],[])
 def test_capture_cannot_be_aliased_to_another_screen(self):
  import copy
  tree=copy.deepcopy(self.tree);tree['id']='2:1';atomic(self.views/'2-1.json',{'nodeId':'2:1','tree':tree});Image.new('RGB',(6,12),'red').save(self.views/'2-1.png')
  atomic(self.root/'design-model.json',{'screens':[{'id':'S','name':'First','figmaNodeId':'1:1'},{'id':'T','name':'Second','figmaNodeId':'2:1'}]})
  atomic(self.root/'import-receipt.json',{'archiveSha256':'a'*64,'files':{'views/'+p.name:sha(p) for p in self.views.iterdir()}})
  self.data['screens']['T']={**self.data['screens']['S'],'figmaNodeId':'2:1','sourceSha256':sha(self.views/'2-1.json'),'referenceSha256':sha(self.views/'2-1.png')}
  with self.assertRaisesRegex(ValueError,'aliased'):self.run_audit()
 def test_cli_visual_review_returns_nonzero_and_persists_report(self):
  out=self.native.root/'report.json';cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'native-visual-audit',
   '--import-root',str(self.root),'--repository',str(self.native.repo),'--receipt',str(self.native.receipt),'--bindings',str(self.bindings),'--out',str(out)]
  for maximum,status in [(0.01,'visual-mismatch-or-source-gap'),(1,'needs-independent-visual-review')]:
   self.data['screens']['S']['maxMismatchFraction']=maximum;self.write()
   result=subprocess.run(cmd,capture_output=True,text=True)
   self.assertEqual(result.returncode,2,result.stderr);self.assertEqual(json.loads(out.read_text())['status'],status)
 def test_reference_copy_is_never_actual_render_proof(self):
  # A changed import can contain an identical image, but cannot become app provenance.
  Image.new('RGB',(6,12),'blue').save(self.views/'1-1.png');self.write_import();self.data['screens']['S']['referenceSha256']=sha(self.views/'1-1.png')
  with self.assertRaisesRegex(ValueError,'Reference copy'):self.run_audit()

 def test_transparency_is_not_silently_flattened(self):
  Image.new('RGBA',(6,12),(255,255,255,0)).save(self.views/'1-1.png');self.write_import();self.data['screens']['S']['referenceSha256']=sha(self.views/'1-1.png')
  r=self.run_audit();self.assertEqual(r['screens'][0]['comparisonStatus'],'blocked-transparency');self.assertFalse(r['visualAcceptance'])

 def test_blocked_viewport_cannot_pass_with_permissive_threshold(self):
  self.tree['box']['h']=24;Image.new('RGB',(6,24),'white').save(self.views/'1-1.png');self.write_import()
  self.data['screens']['S'].update(sourceSha256=sha(self.views/'1-1.json'),referenceSha256=sha(self.views/'1-1.png'),maxMismatchFraction=1)
  r=self.run_audit();self.assertEqual(r['status'],'visual-mismatch-or-source-gap');self.assertFalse(r['visualAcceptance'])
 def test_wrong_reference_density_is_invalid_even_for_blocked_viewport(self):
  self.tree['box']['h']=24;self.write_import();self.data['screens']['S']['sourceSha256']=sha(self.views/'1-1.json')
  with self.assertRaisesRegex(ValueError,'Reference raster'):self.run_audit()
 def test_blocked_screen_still_requires_current_source_binding(self):
  self.tree['box']['h']=24;Image.new('RGB',(6,24),'white').save(self.views/'1-1.png');self.write_import()
  self.data['screens']['S']['referenceSha256']=sha(self.views/'1-1.png')
  with self.assertRaisesRegex(ValueError,'Stale visual'):self.run_audit()
 def test_invalid_source_viewport_is_not_accepted_as_gap(self):
  self.tree['box']['h']=0;self.write_import();self.data['screens']['S']['sourceSha256']=sha(self.views/'1-1.json')
  with self.assertRaisesRegex(ValueError,'Invalid source reference'):self.run_audit()

 def test_explicit_root_fill_composite_is_only_diagnostic(self):
  self.tree['fills']=[{'hex':'#ffffff','opacity':1}];self.write_import()
  Image.new('RGBA',(6,12),(255,255,255,100)).save(self.views/'1-1.png');self.write_import()
  self.data['screens']['S'].update(sourceSha256=sha(self.views/'1-1.json'),referenceSha256=sha(self.views/'1-1.png'),referenceComposite={'sourceNodeId':'1:1','backgroundHex':'#ffffff'})
  r=self.run_audit();self.assertEqual(r['comparedScreenCount'],1);self.assertFalse(r['screens'][0]['referenceCompositing']['approvedForAcceptance']);self.assertFalse(r['visualAcceptance'])
 def test_wrong_root_fill_composite_rejected(self):
  self.tree['fills']=[{'hex':'#ffffff','opacity':1}];self.write_import();self.data['screens']['S'].update(sourceSha256=sha(self.views/'1-1.json'),referenceComposite={'sourceNodeId':'1:1','backgroundHex':'#000000'})
  with self.assertRaisesRegex(ValueError,'opaque exported root fill'):self.run_audit()
 def test_translucent_root_fill_cannot_supply_composite(self):
  self.tree['fills']=[{'hex':'#ffffff','opacity':0.5}];self.write_import();self.data['screens']['S'].update(sourceSha256=sha(self.views/'1-1.json'),referenceComposite={'sourceNodeId':'1:1','backgroundHex':'#ffffff'})
  with self.assertRaisesRegex(ValueError,'opaque exported root fill'):self.run_audit()
 def test_mixed_viewports_keep_compatible_screen_diagnostics(self):
  import copy
  from flutter_native import validate_result,plan_cases
  tree=copy.deepcopy(self.tree);tree['id']='2:1';tree['box']['h']=24
  atomic(self.views/'2-1.json',{'nodeId':'2:1','tree':tree});Image.new('RGB',(6,24),'red').save(self.views/'2-1.png')
  atomic(self.root/'design-model.json',{'screens':[{'id':'T','name':'Long screen first','figmaNodeId':'2:1'},{'id':'S','name':'Compatible second','figmaNodeId':'1:1'}]})
  atomic(self.root/'import-receipt.json',{'archiveSha256':'a'*64,'files':{'views/'+p.name:sha(p) for p in self.views.iterdir()}})
  n=self.native;n.plan['cases'][0]['captures'].append('other');atomic(n.evidence/'plan.json',n.plan)
  result=json.loads((n.evidence/'driver-result.json').read_text());result['storedCaptures'].append('other')
  result['framework']['captures']['other']=copy.deepcopy(result['framework']['captures']['screen']);atomic(n.evidence/'driver-result.json',result)
  Image.new('RGB',(6,12),'blue').save(n.evidence/'other.png')
  n.record.update(validate_result(n.evidence,n.runid,plan_cases(n.plan)));n.record['planSha256']=sha(n.evidence/'plan.json');n.write_receipt()
  self.data['nativeReceiptSha256']=sha(n.receipt)
  self.data['screens']['T']={**self.data['screens']['S'],'figmaNodeId':'2:1','sourceSha256':sha(self.views/'2-1.json'),'referenceSha256':sha(self.views/'2-1.png'),'captureName':'other'}
  r=self.run_audit();self.assertEqual(r['comparedScreenCount'],1);self.assertEqual(r['blockedScreenCount'],1);self.assertEqual(r['screenCount'],2)
  self.assertEqual(r['screens'][0]['comparisonStatus'],'blocked-viewport');self.assertTrue(r['screens'][1]['regions'])
