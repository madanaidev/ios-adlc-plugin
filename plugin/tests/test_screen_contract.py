import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore
from screen_contract import validate,render_story,render_case
from screen_fixture import fixture
from agent_context import build

class ScreenContractTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.store=RunStore(Path(self.t.name)/'run')
        self.store.init('https://www.figma.com/design/ABC/Demo?node-id=1-1',self.t.name)
        self.specs,self.details=fixture()
        self.write('design-model.json',{'screens':[{'id':'SCR-ONE','figmaNodeId':'1:1'}]})
        self.write('requirements.json',{'requirements':[{'id':'FR-ONE'}]})
        self.write('screen-specifications.json',self.specs)
    def tearDown(self):self.store.close();self.t.cleanup()
    def write(self,name,data):(self.store.root/name).write_text(json.dumps(data))
    def test_rich_description_contains_screen_and_cases(self):
        validate(self.store,self.details);body=render_story(self.details['PLAN-1'],self.specs)
        for text in ('WELCOME-01','AC-WEL-01','safeAreas','UT-WEL-01','UIT-WEL-01','Test data:','Expected results:','guard','definitionOfDone'):self.assertIn(text,body)
    def test_missing_component_coverage_fails(self):
        self.details['PLAN-1']['testSubtasks']['ui'][0]['componentIds']=[]
        with self.assertRaises(ValueError):validate(self.store,self.details)
    def test_unapproved_navigation_fails(self):
        self.specs['SCR-ONE']['components'][0]['interaction']['sourceKind']='assumed';self.write('screen-specifications.json',self.specs)
        with self.assertRaises(ValueError):validate(self.store,self.details)
    def test_missing_responsive_tests_fails(self):
        self.details['PLAN-1']['testSubtasks']['ui'][0]['categories']=['presence','navigation','accessibility']
        with self.assertRaises(ValueError):validate(self.store,self.details)
    def test_missing_numbered_steps_fails(self):
        self.details['PLAN-1']['testSubtasks']['ui'][0]['stepsDetailed']=[]
        with self.assertRaises(ValueError):validate(self.store,self.details)
    def test_context_lists_scoped_current_hashes(self):
        self.write('project-profile.json',{'appType':'mobile'});self.write('setup-report.json',{})
        context=build(self.store,'design');self.assertEqual(len(context['inputs']),2)
        self.assertEqual(context['approvalAuthority'],'user-only')
        before=context['inputs'][0]['sha256'];self.write('project-profile.json',{'appType':'changed'})
        self.assertNotEqual(build(self.store,'design')['inputs'][0]['sha256'],before)

    def test_subtasks_are_created_with_verified_parent_and_full_description(self):
        from connectors import create_jira_test_subtasks
        import hashlib
        self.write('jira-plan.json',{'issues':[{'planId':'PLAN-1','sourceRequirements':['FR-ONE']}]})
        self.write('jira-story-details.json',self.details)
        e=self.store.prepare_effect('jira','APP','parent',{})
        self.store.search_result(e['marker'],[],{'tool':'search','allPagesRead':True,'searchedAt':'now'})
        auth={'source':'test fixture','target':'APP','action':'jira.create'}
        self.store.dispatch(e['marker'],auth)
        parent={'key':'APP-1','marker':e['marker'],'target':'APP','tool':'create','environment':'test'}
        self.store.confirm(e['marker'],parent);self.write('jira-receipts.json',{'PLAN-1':parent})
        class Adapter:
            environment='test';search_tool='search';create_tool='create'
            def __init__(self):self.data={};self.count=1
            def subtask_issue_type(self,project):return 'Sub-task'
            def project_issue_types(self,project):return {'Story','Sub-task'}
            def search_pages(self,project,marker):yield []
            def create(self,project,payload):
                self.count+=1;key='APP-'+str(self.count);self.data[key]=payload
                return {'key':key,'marker':payload['marker'],'target':project,'tool':'create','environment':'test','parentKey':payload['parentKey']}
            def read_issue(self,project,key):return self.data[key]
        adapter=Adapter();receipts=create_jira_test_subtasks(self.store,adapter,'APP',auth)
        self.assertEqual(len(receipts),2)
        self.assertEqual(adapter.count,3)
        for receipt in receipts.values():
            self.assertEqual(receipt['parentKey'],'APP-1')
            self.assertIn('Expected results:',adapter.data[receipt['key']]['description'])
            self.assertEqual(receipt['descriptionSha256'],hashlib.sha256(adapter.data[receipt['key']]['description'].encode()).hexdigest())
        create_jira_test_subtasks(self.store,adapter,'APP',auth)
        self.assertEqual(adapter.count,3)

    def test_unresolved_route_can_be_previewed_but_not_approved(self):
        self.specs['SCR-ONE']['components'][0]['interaction']['sourceKind']='unknown'
        self.write('screen-specifications.json',self.specs)
        validate(self.store,self.details,allow_unresolved=True)
        with self.assertRaises(ValueError):validate(self.store,self.details)
