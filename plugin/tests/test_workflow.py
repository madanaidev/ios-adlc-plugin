"""Offline contract tests. Fixtures/mocks never constitute live release evidence."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from adlc import atomic, compile_models
from run_store import RunStore, digest
from connectors import create_jira_plan
from render_srs import render
from prepare_srs import prepare
from xcode_runner import execute, run, test_nodes
from validate_artifacts import load

class FakeJira:
    environment='test';search_tool='mock.search';create_tool='mock.create'
    def __init__(self):self.items=[];self.creates=0;self.fail=False
    def project_issue_types(self,project):return {'Story','Task'}
    def search_pages(self,project,marker):
        yield []
        yield [i for i in self.items if i['marker']==marker]
    def create(self,project,payload):
        self.creates+=1
        result={'key':project+'-'+str(self.creates),'target':project,'marker':payload['marker'],'tool':self.create_tool,'environment':'test'}
        self.items.append(result)
        if self.fail:raise TimeoutError('simulated uncertain provider result')
        return result

class WorkflowTests(unittest.TestCase):
    def test_historical_passed_flags_do_not_bypass_current_policy3_acceptance(self):
        from quality_policy import enable
        enable(self.store,version=3)
        self.store.db.execute("UPDATE phases SET status='passed'")
        with patch.object(self.store,'check_outputs'),patch.object(self.store,'gate',side_effect=ValueError('Current visual evidence rejected')):
            with self.assertRaisesRegex(ValueError,'Current visual'):self.store.next()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.repo=self.root/'repo';self.repo.mkdir()
        self.store=RunStore(self.root/'run');self.store.init('https://www.figma.com/design/example',self.repo)
        self.design=load(ROOT/'examples/design-model.json');self.req=load(ROOT/'examples/requirements.json')
        self.design['openQuestions']=[] # authored fixture decisions resolved solely for offline gate tests
        bundle,srs=compile_models(self.design,self.req)
        for n,v in bundle.items():atomic(self.store.root/(n+'.json'),v)
        self.spec={'schemaVersion':'1.0','screens':[{'screenId':'SCR-HOME-001','requirementIds':['FR-HOME-001'],
            'purpose':'Display Home','layout':'Vertical layout',**{k:['Evidenced demo behavior'] for k in ('interactions','navigation','states','validation','accessibility','dataContracts','unitTestCases','uiTestCases')}}],
            'openQuestions':[],'decisions':['Offline fixture decisions; not release evidence']}
        atomic(self.store.root/'srs-model.json',self.spec);atomic(self.store.root/'SRS.md',render(self.design,self.req,self.spec))
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def pass_phase(self,name):
        attempt=self.store.begin(name);return self.store.finish(name,attempt['nonce'],'passed',['offline contract fixture'])
    def through_srs(self):
        for phase in ('design','requirements','srs'):self.pass_phase(phase)
    def effect(self):return self.store.prepare_effect('jira','APP','FR-HOME-001',{'summary':'test'})['marker']
    def search(self,marker,matches=()):return self.store.search_result(marker,list(matches),{'tool':'mock.search','allPagesRead':True,'searchedAt':'2026-10-06'})
    def auth(self):return {'source':'offline test authorization','target':'APP','action':'jira.create'}
    def receipt(self,marker,key='APP-1'):return {'marker':marker,'target':'APP','key':key,'tool':'mock.create','environment':'test'}
    def test_init_resume_same_run(self):self.assertEqual(self.store.init('https://www.figma.com/design/example',self.repo)['runId'],self.store.snapshot()['runId'])
    def test_input_change_refused(self):
        with self.assertRaises(ValueError):self.store.init('https://figma.com/design/other',self.repo)
    def test_dependency_gate(self):
        with self.assertRaises(ValueError):self.store.begin('implementation')
    def test_parallel_writer_refused(self):
        self.store.begin('design');other=RunStore(self.store.root)
        try:
            with self.assertRaises(ValueError):other.begin('design')
        finally:other.close()
    def test_stale_nonce_refused(self):
        self.store.begin('design')
        with self.assertRaises(ValueError):self.store.finish('design','invalid','passed',['test'])
    def test_missing_output_rollback(self):
        (self.store.root/'design-model.json').unlink();attempt=self.store.begin('design')
        with self.assertRaises(ValueError):self.store.finish('design',attempt['nonce'],'passed',['test'])
        self.assertEqual(self.store.phase('design')['status'],'running')
    def test_design_file_identity(self):
        self.design['figma']['fileKey']='wrong';atomic(self.store.root/'design-model.json',self.design)
        with self.assertRaises(ValueError):self.pass_phase('design')
    def test_completed_artifact_hash(self):
        self.pass_phase('design');atomic(self.store.root/'design-model.json',{**self.design,'openQuestions':['changed']})
        with self.assertRaises(ValueError):self.store.begin('requirements')
    def test_srs_blocks_questions(self):
        self.pass_phase('design');self.pass_phase('requirements');self.spec['openQuestions']=['Unknown behavior'];atomic(self.store.root/'srs-model.json',self.spec)
        with self.assertRaises(ValueError):self.pass_phase('srs')
    def test_srs_blocks_design_questions(self):
        self.design['openQuestions']=['What happens offline?'];atomic(self.store.root/'design-model.json',self.design)
        self.pass_phase('design');self.pass_phase('requirements')
        with self.assertRaises(ValueError):self.pass_phase('srs')
    def test_srs_blocks_requirement_questions(self):
        self.req['openQuestions']=['Which validation rule?'];atomic(self.store.root/'requirements.json',self.req)
        self.pass_phase('design');self.pass_phase('requirements')
        with self.assertRaises(ValueError):self.pass_phase('srs')
    def test_srs_blocks_assumed_behavior(self):
        self.req['requirements'][0]['source']['kind']='assumed';atomic(self.store.root/'requirements.json',self.req)
        self.pass_phase('design');self.pass_phase('requirements')
        with self.assertRaises(ValueError):self.pass_phase('srs')
    def test_invalidation_clears_dependent_nonce(self):
        self.pass_phase('design');attempt=self.store.begin('requirements');affected=self.store.invalidate('design','Changed design input')
        self.assertIn('github',affected)
        with self.assertRaises(ValueError):self.store.finish('requirements',attempt['nonce'],'passed',['test'])
    def test_artifact_escape_rejected(self):
        for path in ('../secret','/tmp/secret'):
            with self.assertRaises(ValueError):self.store.safe_path(path)
    def test_artifact_symlink_escape_rejected(self):
        (self.store.root/'escape').symlink_to(self.repo,target_is_directory=True)
        with self.assertRaises(ValueError):self.store.safe_path('escape/file')
    def test_search_required_before_dispatch(self):
        with self.assertRaises(ValueError):self.store.dispatch(self.effect(),self.auth())
    def test_pagination_evidence_required(self):
        with self.assertRaises(ValueError):self.store.search_result(self.effect(),[],{'tool':'mock.search'})
    def test_authorization_target_required(self):
        m=self.effect();self.search(m)
        with self.assertRaises(ValueError):self.store.dispatch(m,{**self.auth(),'target':'OTHER'})
    def test_ambiguous_duplicate_search_blocks(self):
        m=self.effect()
        with self.assertRaises(ValueError):self.search(m,[self.receipt(m),self.receipt(m,'APP-2')])
    def test_uncertain_write_cannot_redispatch(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth());self.store.uncertain(m)
        with self.assertRaises(ValueError):self.store.dispatch(m,self.auth())
        with self.assertRaises(ValueError):self.search(m)
    def test_uncertain_reconciles_from_match(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth());self.store.uncertain(m)
        self.assertEqual(self.search(m,[self.receipt(m)])['state'],'confirmed')
    def test_payload_change_refused(self):
        self.effect()
        with self.assertRaises(ValueError):self.store.prepare_effect('jira','APP','FR-HOME-001',{'summary':'different'})
    def test_receipt_project_mismatch(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth())
        with self.assertRaises(ValueError):self.store.confirm(m,self.receipt(m,'OTHER-1'))
    def test_confirm_is_idempotent(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth());r=self.receipt(m)
        self.store.confirm(m,r);self.assertEqual(self.store.confirm(m,r)['receipt'],r)
    def test_receipts_survive_invalidation(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth());self.store.confirm(m,self.receipt(m))
        self.store.invalidate('design','refresh');self.assertEqual(self.store.effect(m)['state'],'confirmed')
    def test_effect_persists_after_reopen(self):
        m=self.effect();self.search(m);self.store.dispatch(m,self.auth());self.store.close();self.store=RunStore(self.root/'run')
        self.assertEqual(self.store.effect(m)['state'],'dispatched')
    def test_offline_jira_end_to_end_and_resume(self):
        self.through_srs();connector=FakeJira();result=create_jira_plan(self.store,connector,'APP',self.auth())
        self.assertEqual(connector.creates,1);self.store.validate_bundle()
        self.assertEqual(result,create_jira_plan(self.store,connector,'APP',self.auth()));self.assertEqual(connector.creates,1)
        self.store.begin('jira') # mutable Jira artifacts don't corrupt immutable SRS snapshot
    def test_offline_jira_timeout_reconciles_no_duplicate(self):
        self.through_srs();connector=FakeJira();connector.fail=True
        with self.assertRaises(TimeoutError):create_jira_plan(self.store,connector,'APP',self.auth())
        connector.fail=False;create_jira_plan(self.store,connector,'APP',self.auth());self.assertEqual(connector.creates,1)
    def test_mock_receipts_cannot_pass_live_jira_gate(self):
        self.through_srs();create_jira_plan(self.store,FakeJira(),'APP',self.auth())
        with self.assertRaises(ValueError):self.pass_phase('jira')
    def test_wrong_srs_document_rejected(self):
        self.pass_phase('design');self.pass_phase('requirements')
        atomic(self.store.root/'SRS.md','UNRELATED DOCUMENT\n')
        with self.assertRaises(ValueError):self.pass_phase('srs')
    def test_next_continues_independent_phase(self):
        self.through_srs();attempt=self.store.begin('jira')
        self.store.finish('jira',attempt['nonce'],'blocked',[],['Connector unavailable'])
        self.assertEqual(self.store.next()['phase'],'codebase')
    def test_prepare_existing_run_preserves_jira_receipts(self):
        self.through_srs();create_jira_plan(self.store,FakeJira(),'APP',self.auth())
        keys=load(self.store.root/'jira-plan.json')['createdKeys']
        prepare(self.store.root)
        self.assertEqual(load(self.store.root/'jira-plan.json')['createdKeys'],keys)
    def test_invalid_evidence_rolls_back(self):
        attempt=self.store.begin('design')
        with self.assertRaises(ValueError):self.store.finish('design',attempt['nonce'],'passed',[''])
        self.assertEqual(self.store.phase('design')['status'],'running')
    def test_render_contains_engineering_cases(self):
        self.assertIn('### uiTestCases',render(self.design,self.req,self.spec))
    def test_render_missing_screen_rejected(self):
        self.spec['screens'][0]['screenId']='SCR-WRONG'
        with self.assertRaises(ValueError):render(self.design,self.req,self.spec)
    def test_no_mac_build_claim(self):
        with patch('xcode_runner.platform.system',return_value='Linux'),self.assertRaises(ValueError):run(self.store.root,self.repo,self.repo/'Demo.xcodeproj','Demo','sim')
        self.assertFalse((self.store.root/'xcode-receipt.json').exists())
    def test_command_runner_preserves_failure(self):
        result=execute([sys.executable,'-c','raise SystemExit(7)'],self.repo,self.root/'failure.log',5)
        self.assertEqual(result['exitCode'],7);self.assertEqual(result['logSha256'],digest(self.root/'failure.log'))
    def test_command_runner_times_out(self):
        result=execute([sys.executable,'-c','import time; time.sleep(2)'],self.repo,self.root/'timeout.log',0.02)
        self.assertEqual(result['exitCode'],124)
    def test_result_tree_parser(self):
        tree={'testNodes':[{'nodeType':'Test Case','nodeIdentifier':'DemoTests/CounterTests/testIncrement()','result':'Passed'}]}
        self.assertEqual(test_nodes(tree),{'DemoTests/CounterTests/testIncrement':'Passed'})


    def test_unit_gate_rejects_hash_valid_placeholder_source(self):
        source=self.repo/'PlaceholderTests.swift';source.write_text('import XCTest\nclass Tests: XCTestCase { func testHome() { XCTAssertTrue(true) } }')
        atomic(self.store.root/'unit-tests.json',{'schemaVersion':'1.0','kind':'unit-tests','entries':[{'path':source.name,'sha256':digest(source),'requirementIds':[r['id'] for r in self.req['requirements']],'testIds':['Tests/testHome']}]})
        with self.assertRaisesRegex(ValueError,'unconditional passing assertion'):self.store.gate('unit-tests')
    def test_ui_gate_rejects_placeholders_even_when_app_launches(self):
        source=self.repo/'PlaceholderUITests.swift';source.write_text('import XCTest\nclass UITests: XCTestCase { let app=XCUIApplication(); func testHome() { app.launch(); XCTAssertTrue(true) } }')
        atomic(self.store.root/'ui-tests.json',{'schemaVersion':'1.0','kind':'ui-tests','entries':[{'path':source.name,'sha256':digest(source),'requirementIds':[r['id'] for r in self.req['requirements']],'testIds':['UITests/testHome']}]})
        with self.assertRaisesRegex(ValueError,'unconditional passing assertion'):self.store.gate('ui-tests')

if __name__=='__main__':unittest.main()
