import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from agent_evaluations import grade_contract, evaluate, digest, RUBRIC


class AgentEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.task={'nodeId':'1:1','tree':{'id':'1:1','children':[{'id':'1:2','text':'Hello'}]}}
        self.output={'nodeId':'1:1','components':[{'id':'CMP','nodeIds':['1:2'],'name':'Copy','role':'text','layout':'24pt','appearance':'green','copy':'Hello','resourceRefs':[],'accessibility':'label','interactive':False}], 'flows':[],'questions':[], 'unitCases':[], 'uiCases':[]}
        case={'caseId':'UT1','title':'Initial state','preconditions':'fresh launch','steps':['Read state'],'expectedResults':['Signed out'],'componentIds':['CMP'],'categories':['initial-state'],'behaviorSource':'proposed'}
        self.output['unitCases']=[case]
        self.output['uiCases']=[{**case,'caseId':'UI1'}]

    def test_grounded_draft_passes_contract_only(self):
        self.assertEqual(grade_contract(self.task,self.output),[])

    def test_invented_observed_route_fails(self):
        self.output['flows']=[{'trigger':'tap','destination':'home','sourceKind':'observed','sourceEvidence':'inferred'}]
        self.assertTrue(any('routing' in e for e in grade_contract(self.task,self.output)))

    def test_missing_exact_copy_fails(self):
        self.output['components'][0]['copy']='Generic greeting'
        self.assertTrue(any('copy' in e for e in grade_contract(self.task,self.output)))

    def test_empty_test_steps_fail(self):
        self.output['uiCases'][0]['steps']=[]
        self.assertTrue(grade_contract(self.task,self.output))

    def test_unknown_component_case_fails(self):
        self.output['unitCases'][0]['componentIds']=['other']
        self.assertTrue(grade_contract(self.task,self.output))

    def test_no_review_or_trial_cannot_qualify(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);(root/'eval/tasks').mkdir(parents=True);(root/'results/t1').mkdir(parents=True)
            (root/'eval/tasks/design.json').write_text(json.dumps(self.task))
            (root/'eval/suite.json').write_text(json.dumps({'minimumTrialsPerTask':3,'tasks':[{'id':'one','source':'tasks/design.json','trials':['t1']}]}))
            (root/'results/t1/result.json').write_text(json.dumps(self.output));(root/'results/t1/story.md').write_text('Story')
            report=evaluate(root/'eval/suite.json',root/'results')
            self.assertFalse(report['offlineQualityPassed']);self.assertFalse(report['productionReady'])

    def test_stale_review_and_self_review_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);task=root/'eval/tasks';folder=root/'results/t1';task.mkdir(parents=True);folder.mkdir(parents=True)
            (task/'design.json').write_text(json.dumps(self.task));(task/'design.png').write_bytes(b'image')
            (root/'instruction.md').write_text('Guidance')
            (root/'eval/suite.json').write_text(json.dumps({'minimumTrialsPerTask':1,'tasks':[{'id':'one','source':'tasks/design.json','trials':['t1']}]}))
            (folder/'result.json').write_text(json.dumps(self.output));(folder/'story.md').write_text('Story')
            (folder/'trial-record.json').write_text(json.dumps({'taskId':'one','producer':'agent','host':'trial-host','sourceSha256':digest(task/'design.json'),'screenshotSha256':digest(task/'design.png'),'instructionHashes':{'instruction.md':digest(root/'instruction.md')}}))
            review={'reviewer':'agent','artifactHashes':{},'criteria':{k:{'status':'passed','evidence':'specific review'} for k in RUBRIC},'blockers':[]}
            (folder/'review.json').write_text(json.dumps(review))
            report=evaluate(root/'eval/suite.json',root/'results');errors=report['tasks'][0]['trials'][0]['errors']
            self.assertIn('Independent reviewer required',errors);self.assertIn('Review is stale or incomplete',errors)
            review['reviewer']='reviewer';review['artifactHashes']={n:digest(folder/n) for n in ('result.json','story.md')};(folder/'review.json').write_text(json.dumps(review))
            self.assertTrue(evaluate(root/'eval/suite.json',root/'results')['offlineQualityPassed'])
            (root/'instruction.md').write_text('Changed guidance')
            self.assertFalse(evaluate(root/'eval/suite.json',root/'results')['offlineQualityPassed'])

    def test_unstyled_frame_empty_appearance_is_valid(self):
        self.task['tree']['children'][0]['type']='FRAME'
        self.output['components'][0]['appearance']={}
        self.assertEqual(grade_contract(self.task,self.output),[])

    def test_styled_node_empty_appearance_is_rejected(self):
        self.task['tree']['children'][0]['type']='RECTANGLE'
        self.task['tree']['children'][0]['fills']=[{'hex':'#ffffff'}]
        self.output['components'][0]['appearance']={}
        self.assertIn('Missing component appearance',grade_contract(self.task,self.output))

    def test_duplicate_case_ids_across_unit_ui_fail(self):
        self.output['uiCases'][0]['caseId']=self.output['unitCases'][0]['caseId']
        self.assertIn('Missing/duplicate test case ID',grade_contract(self.task,self.output))

    def test_uncovered_major_region_fails(self):
        self.task['tree']['children'].append({'id':'1:3','type':'RECTANGLE'})
        self.assertTrue(any('major source regions' in e for e in grade_contract(self.task,self.output)))
