import json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore,digest
from capture_registry import record,validate


class CaptureRegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.s=RunStore(self.root/'run');self.s.init('https://www.figma.com/design/ABC/Test',self.root)
        self.actual=self.s.root/'actual.png';self.actual.write_bytes(b'synthetic-native-capture-fixture')
        self.s.db.execute("UPDATE phases SET status='running',nonce='attempt-1' WHERE name='implementation'")
        self.e={'actualSha256':digest(self.actual),'screenId':'S','theme':'light','locale':'en'}
        for key in ('captureLog','identityLog'):
            p=self.s.root/(key+'.log');p.write_text('synthetic execution fixture');self.e[key]={'path':p.name,'sha256':digest(p)}
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def test_registered_capture_bound_to_attempt_and_logs(self):
        e=record(self.s,self.e,self.actual);self.assertTrue(validate(self.s,e,'S','light','en'))
    def test_host_written_capture_json_cannot_pass(self):
        with self.assertRaisesRegex(ValueError,'not a registered'):validate(self.s,self.e,'S','light','en')
    def test_tampered_receipt_and_log_rejected(self):
        e=record(self.s,self.e,self.actual);e['screenId']='wrong'
        with self.assertRaisesRegex(ValueError,'not a registered'):validate(self.s,e,'S','light','en')
        e['screenId']='S';(self.s.root/'captureLog.log').write_text('changed')
        with self.assertRaises(ValueError):validate(self.s,e,'S','light','en')
    def test_old_attempt_cannot_be_reused(self):
        e=record(self.s,self.e,self.actual);self.s.db.execute("UPDATE phases SET nonce='attempt-2' WHERE name='implementation'")
        with self.assertRaisesRegex(ValueError,'stale'):validate(self.s,e,'S','light','en')
    def test_capture_outside_active_implementation_blocked(self):
        self.s.db.execute("UPDATE phases SET status='pending',nonce=NULL WHERE name='implementation'")
        with self.assertRaisesRegex(ValueError,'active implementation'):record(self.s,self.e,self.actual)
