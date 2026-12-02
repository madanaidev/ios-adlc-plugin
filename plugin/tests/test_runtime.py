import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from adlc import parse_figma, compile_models, generate, diff_models
from validate_artifacts import load, validate_bundle, validate_schema

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.bundle={n:load(ROOT/'examples'/(n+'.json')) for n in ('design-model','requirements','jira-plan','traceability')}
        self.design=self.bundle['design-model'];self.req=self.bundle['requirements']
    def rejects(self):
        with self.assertRaises(ValueError): validate_bundle(self.bundle)
    def test_url_node_normalization(self):
        self.assertEqual(parse_figma('https://www.figma.com/design/abc/Demo?node-id=12-34')['nodeId'],'12:34')
    def test_encoded_node(self):
        self.assertEqual(parse_figma('https://figma.com/file/abc?node-id=12%3A34')['nodeId'],'12:34')
    def test_reject_foreign_host_and_bad_url(self):
        for url in ('http://figma.com/design/abc','https://figma.com.evil/design/abc','https://evil@figma.com/design/abc','https://figma.com/proto/abc','https://figma.com/design/abc?node-id=x','https://figma.com/design/abc?node-id=1-2&node-id=3-4','https://figma.com/design/abc?node-id='):
            with self.subTest(url=url),self.assertRaises(ValueError):parse_figma(url)
    def test_actual_schema_enforced(self):
        self.req['requirements'][0]['acceptanceCriteria']=[];self.rejects()
    def test_pattern_requires_string(self):
        self.req['requirements'][0]['id']=123;self.rejects()
    def test_unknown_properties_rejected(self):
        self.design['secret']='unexpected';self.rejects()
    def test_duplicate_requirement(self):
        self.req['requirements'].append(copy.deepcopy(self.req['requirements'][0]));self.rejects()
    def test_unknown_screen(self):
        self.req['requirements'][0]['screens']=['SCR-UNKNOWN'];self.rejects()
    def test_unknown_jira_requirement(self):
        self.bundle['jira-plan']['issues'][0]['sourceRequirements']=['FR-UNKNOWN'];self.rejects()
    def test_missing_plan_coverage(self):
        self.bundle['jira-plan']['issues']=[];self.rejects()
    def test_missing_trace_coverage(self):
        self.bundle['traceability']['links']=[];self.rejects()
    def test_duplicate_trace(self):
        self.bundle['traceability']['links']*=2;self.rejects()
    def test_missing_source_node(self):
        self.bundle['traceability']['links'][0]['figmaNodeIds']=[];self.rejects()
    def test_unknown_component(self):
        self.design['screens'][0]['components']=['CMP-MISSING'];self.rejects()
    def test_component_source_requirement(self):
        self.design['components']=[{'id':'CMP-BUTTON','name':'Button','figmaNodeId':'1:3','source':{'kind':'observed'}}]
        self.design['screens'][0]['components']=['CMP-BUTTON']
        self.req['requirements'][0]['source']['figmaNodeId']='1:3'
        self.bundle['traceability']['links'][0]['figmaNodeIds']=['1:3']
        validate_bundle(self.bundle)
    def test_flow_unknown_screen(self):
        self.design['flows']=[{'id':'FLOW-1','fromScreen':'SCR-MISSING','toScreen':'SCR-HOME-001','trigger':'tap','source':{'kind':'observed'}}];self.rejects()
    def test_id_type_mismatch(self):
        self.req['requirements'][0]['type']='business_rule';self.rejects()
    def test_create_requires_duplicate_search(self):
        self.bundle['jira-plan']['mode']='auto_create';self.rejects()
    def test_unconfirmed_jira_key(self):
        self.bundle['traceability']['links'][0]['jiraKeys']=['APP-1'];self.rejects()
    def test_completion_rejects_empty_evidence(self):
        with self.assertRaises(ValueError):validate_bundle(self.bundle,complete=True)
    def test_deterministic_compiler(self):
        self.assertEqual(compile_models(self.design,self.req),compile_models(self.design,self.req))
    def test_generate_and_validate_offline(self):
        with tempfile.TemporaryDirectory() as t:
            out=Path(t)/'bundle'
            state=generate(ROOT/'examples/design-model.json',ROOT/'examples/requirements.json',out)
            validate_bundle({n:load(out/(n+'.json')) for n in self.bundle})
            validate_schema('adlc-run',state)
            self.assertEqual(state['phases']['jira']['status'],'blocked')
            self.assertIn('FR-HOME-001',(out/'SRS.md').read_text())
            with self.assertRaises(ValueError):generate(ROOT/'examples/design-model.json',ROOT/'examples/requirements.json',out)
    def test_design_diff(self):
        new=copy.deepcopy(self.design);new['screens'][0]['name']='Changed'
        self.assertEqual(diff_models(self.design,new)['changed'],['SCR-HOME-001'])
    def test_shared_token_change(self):
        new=copy.deepcopy(self.design);new['tokens']={'color':'red'}
        self.assertTrue(diff_models(self.design,new)['sharedDesignChanged'])
    def test_cross_file_diff_rejected(self):
        new=copy.deepcopy(self.design);new['figma']['fileKey']='another'
        with self.assertRaises(ValueError):diff_models(self.design,new)

if __name__=='__main__':unittest.main()
