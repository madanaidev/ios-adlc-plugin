import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore
from project_memory import record,snapshot

class ProjectMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.store=RunStore(Path(self.temp.name)/'run')
        self.store.init('https://www.figma.com/design/ABC/Demo?node-id=1-1',self.temp.name)
    def tearDown(self):self.store.close();self.temp.cleanup()
    def test_decision_is_idempotent_and_revised_with_history(self):
        d={'key':'stack.backend','value':'NestJS','status':'user-decided','source':'user message'}
        record(self.store,d);record(self.store,d)
        self.assertEqual(snapshot(self.store)['decisions']['stack.backend']['revision'],1)
        record(self.store,{**d,'value':'Django'})
        self.assertEqual(snapshot(self.store)['decisions']['stack.backend']['revision'],2)
        self.assertEqual(self.store.db.execute("SELECT COUNT(*) FROM events WHERE kind='decision-recorded'").fetchone()[0],2)
    def test_recording_decision_is_not_document_approval(self):
        record(self.store,{'key':'module.auth','value':'email','status':'user-decided','source':'message'})
        self.assertIsNone(self.store.db.execute("SELECT value FROM metadata WHERE key='documentationApproval'").fetchone())
    def test_secret_fields_and_tokens_are_rejected(self):
        for value in ({'password':'secret'},'github_pat_example123'):
            with self.assertRaises(ValueError):record(self.store,{'key':'project.config','value':value,'source':'message','status':'observed'})
    def test_memory_survives_reopen(self):
        record(self.store,{'key':'flow.entry','value':'login','status':'proposed','source':'design interpretation'})
        path=self.store.root;self.store.close();self.store=RunStore(path)
        self.assertEqual(snapshot(self.store)['decisions']['flow.entry']['status'],'proposed')
