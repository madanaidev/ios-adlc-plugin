import sys,unittest,tempfile,json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import screen_work_contract as contract
import capture_simulator as capture

class Store:
    def __init__(self,path):self.path=path
    def safe_path(self,name):return self.path/name

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.store=Store(Path(self.tmp.name))
        for name in contract.INPUTS:self.store.safe_path(name).write_text('{}')
        self.store.safe_path('screen-specifications.json').write_text('{"S1":{"name":"Splash"}}')
        self.store.safe_path('jira-story-details.json').write_text(json.dumps({'J1':{'screenIds':['S1'],'requirementIds':['R1'],'testSubtasks':{'unit':[{'id':'U1','screenIds':['S1']}],'ui':[{'id':'UI1','screenIds':['S1']}]}}}))
        self.bp=patch('fidelity_contract.validate_blueprint',return_value=({'screens':{'S1':{'reference':{'path':'source.png','sha256':'abc'}}}},None,None));self.bp.start();self.addCleanup(self.bp.stop)
        self.valid=patch('screen_contract.validate');self.valid.start();self.addCleanup(self.valid.stop)
    def test_packet_links_actual_story_screen_and_tests(self):
        p=contract.build(self.store);self.assertEqual(p['screens']['S1']['tests']['ui'][0]['id'],'UI1');self.assertEqual(p['screens']['S1']['requirementIds'],['R1']);self.assertIn('SRS.md',p['inputHashes'])
    def test_stale_srs_is_rejected(self):
        self.store.safe_path('implementation-context.json').write_text(json.dumps(contract.build(self.store)))
        self.store.safe_path('SRS.md').write_text('changed')
        with self.assertRaisesRegex(ValueError,'stale'):contract.validate_current(self.store)
    def test_missing_screen_story_is_rejected(self):
        self.store.safe_path('jira-story-details.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'No approved story'):contract.build(self.store)
    def test_missing_required_input_is_rejected(self):
        self.store.safe_path('test-plan.json').unlink()
        with self.assertRaises(FileNotFoundError):contract.build(self.store)
    @patch('capture_simulator.platform.system',return_value='Linux')
    def test_linux_cannot_fabricate_capture(self,_):
        with self.assertRaisesRegex(ValueError,'macOS'):capture.capture('id','app','x','y','out','s','default','light','en',0,0)
    @patch('capture_simulator.platform.system',return_value='Darwin')
    def test_ambiguous_simulator_is_rejected(self,_):
        with self.assertRaisesRegex(ValueError,'UDID'):capture.capture('booted','app','x','y','out','s','default','light','en',0,0)
    @patch('capture_simulator.platform.system',return_value='Darwin')
    def test_tolerance_cannot_hide_errors(self,_):
        with self.assertRaisesRegex(ValueError,'caps'):capture.capture('id','app','x','y','out','s','default','light','en',33,.9)

    @patch('capture_simulator.platform.system',return_value='Darwin')
    def test_capture_writes_real_command_hash_and_blocks_wrong_size(self,_):
        from PIL import Image
        impl=self.store.safe_path('implementation.json');impl.write_text('{}')
        ref=self.store.safe_path('reference.png');Image.new('RGB',(10,10),'red').save(ref)
        out=self.store.safe_path('capture')
        def run(command,**kwargs):
            if 'screenshot' in command:Image.new('RGB',(20,10),'red').save(command[-1])
            import subprocess
            return subprocess.CompletedProcess(command,0,'installed','')
        with patch('capture_simulator.subprocess.run',side_effect=run) as native:
            result=capture.capture('explicit-id','test.app',impl,ref,out,'S1','default','light','en',0,0)
        self.assertEqual(result['status'],'blocked')
        self.assertEqual(native.call_count,2)
        evidence=json.loads((out/'capture-evidence.json').read_text())
        self.assertEqual(evidence['actualSha256'],capture.sha(out/'actual.png'))
        self.assertEqual(evidence['implementationDigest'],capture.sha(impl))
        with Image.open(out/'actual.png') as actual:self.assertEqual(actual.size,(20,10))
    @patch('capture_simulator.platform.system',return_value='Darwin')
    def test_uninstalled_app_cannot_create_passed_capture(self,_):
        impl=self.store.safe_path('implementation.json');impl.write_text('{}')
        ref=self.store.safe_path('reference.png');ref.write_text('test')
        import subprocess
        with patch('capture_simulator.subprocess.run',return_value=subprocess.CompletedProcess([],1,'','not installed')):
            with self.assertRaisesRegex(ValueError,'not installed'):capture.capture('id','test.app',impl,ref,self.store.safe_path('capture'),'S1','default','light','en',0,0)
        self.assertFalse(self.store.safe_path('capture/capture-evidence.json').exists())
