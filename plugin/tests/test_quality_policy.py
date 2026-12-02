import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore
from quality_policy import enable,approve,documentation_digest,require_approval,stories,DOCUMENTS,document_hashes

class QualityPolicyTests(unittest.TestCase):
    def test_policy3_documents_require_interaction_inventory_before_approval(self):
        from unittest.mock import patch
        self.docs();enable(self.s,version=3)
        self.write('qa-data-plan.json',{});self.write('edge-case-matrix.json',{})
        self.write('design-trace.json',{})
        with patch('project_qa.plan'):
            with self.assertRaisesRegex(ValueError,'interaction inventory'):documentation_digest(self.s)

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name);self.s=RunStore(self.root/'run')
        self.s.init('https://www.figma.com/design/ABC/Demo?node-id=1-1',self.root)
        enable(self.s)
        self.profile={'appType':'mobile','mobileStrategy':'native-ios','frontendStack':'SwiftUI','backendStack':'NestJS','database':'PostgreSQL','repository':str(self.root),'jiraProject':'APP','deploymentTarget':'staging','architecture':'MVVM','decisionSource':'user choice','languages':['en'],'themeModes':['light']}
        self.write('project-profile.json',self.profile)
        self.write('stack-decision.json',{'selected':{k:self.profile[k] for k in ('frontendStack','backendStack','database','architecture')},'rationale':'existing conventions','alternatives':'Flutter with separate runner','userDecisionSource':'user selected native iOS'})
        self.write('setup-report.json',{k:{'status':'passed','checkedAt':'2026-10-06','tool':'fixture-only','evidence':'local test fixture'} for k in ('interpreter','repository','design-input','jira','github','xcode')})
    def tearDown(self):self.s.close();self.temp.cleanup()
    def write(self,name,data):
        (self.s.root/name).write_text(json.dumps(data) if not isinstance(data,str) else data)
    def docs(self):
        for n in DOCUMENTS:
            if n not in ('project-profile.json','stack-decision.json','setup-report.json'):self.write(n,{} if n.endswith('.json') else 'document')
        from screen_fixture import fixture
        specs,details=fixture()
        self.write('screen-specifications.json',specs);self.write('jira-story-details.json',details)
        self.write('design-model.json',{'screens':[{'id':'SCR-ONE','figmaNodeId':'1:1'}]})
        self.write('requirements.json',{'requirements':[{'id':'FR-ONE'}]})
        self.write('module-plan.json',{'modules':[{'id':'MOD-WELCOME','name':'Welcome','purpose':'entry','scope':'welcome','outOfScope':'payments','decisionSource':'user message','screenIds':['SCR-ONE'],'requirementIds':['FR-ONE'],'flows':[]}]})
        self.write('visual-criteria.json',{'SCR-ONE|light|en':{'channelTolerance':0,'maxMismatchFraction':0}})
        self.write('integration-scope.json',{'jira':'APP','github':'owner/app','allowedActions':['jira.create','jira.update','github.create']})
        from fidelity_fixture import blueprint_fixture
        blueprint_fixture(self.s.root,self.root/'design-import')
        self.review()

    def review(self):
        self.write('document-review.json',{'producer':'fixture-producer','reviewer':'fixture-reviewer','reviewedAt':'2026-10-07','status':'passed','blockers':[],'documentHashes':document_hashes(self.s),'criteria':{k:{'status':'passed','evidence':'fixture reviewer inspected source and document'} for k in ('design-grounding','component-detail','test-quality','flow-honesty','usability')}})
    def test_requires_current_user_approval(self):
        self.docs()
        with self.assertRaises(ValueError):require_approval(self.s)
        decision={'approved':True,'approvedBy':'Project Owner','decisionSource':'user message','approvedAt':'2026-10-06','documentDigest':documentation_digest(self.s)}
        approve(self.s,decision);require_approval(self.s)
        self.write('api-contracts.md','changed')
        with self.assertRaises(ValueError):require_approval(self.s)
    def test_missing_approval_blocks_external_write_preparation(self):
        self.docs()
        with self.assertRaises(ValueError):self.s.prepare_effect('jira','APP','story',{'summary':'login'})

    def test_missing_approval_prevents_jira_begin(self):
        self.docs()
        with self.assertRaises(ValueError):self.s.begin('jira')
        self.assertEqual(self.s.phase('jira')['status'],'pending')
    def test_no_mobile_platform_silent_conversion(self):
        self.profile['mobileStrategy']='flutter';self.write('project-profile.json',self.profile)
        with self.assertRaises(ValueError):self.s.begin('design')
    def test_story_requires_both_test_subtask_types(self):
        self.docs()
        self.write('jira-plan.json',{'issues':[{'planId':'PLAN-1'}]})
        self.write('jira-story-details.json',{'PLAN-1':{'description':'desc','branchName':'feature/login','scope':'login','outOfScope':'payments','implementationNotes':'inject repo','acceptanceCriteria':['valid login'],'dependencies':[],'testSubtasks':{'unit':[{'caseId':'U1','title':'login','preconditions':'registered','steps':'login','expectedResult':'session'}],'ui':[]}}})
        with self.assertRaises(ValueError):stories(self.s)
    def test_coding_cannot_skip_jira_gate(self):
        self.docs();approve(self.s,{'approved':True,'approvedBy':'Project Owner','decisionSource':'user message','approvedAt':'2026-10-06','documentDigest':documentation_digest(self.s)})
        self.s.db.execute("UPDATE phases SET status='passed' WHERE name='architecture'")
        with self.assertRaisesRegex(ValueError,'Jira'):self.s.begin('implementation')

    def test_stack_choice_must_match_profile(self):
        self.write('stack-decision.json',{'selected':{},'rationale':'reason','alternatives':'other stack','userDecisionSource':'message'})
        with self.assertRaisesRegex(ValueError,'Stack decision'):self.s.begin('design')

    def test_unverified_setup_blocks_phase(self):
        self.write('setup-report.json',{})
        with self.assertRaisesRegex(ValueError,'Setup'):self.s.begin('design')

    def test_empty_document_cannot_be_approved(self):
        self.docs();self.write('api-contracts.md','')
        with self.assertRaisesRegex(ValueError,'empty'):documentation_digest(self.s)

    def test_discovery_precedes_approval_request(self):
        for n in ('design','requirements','srs'):
            self.s.db.execute("UPDATE phases SET status='passed' WHERE name=?",(n,))
        self.assertEqual(self.s.next()['phase'],'codebase')

    def test_offline_design_does_not_require_jira_connection(self):
        setup={k:{'status':'passed','checkedAt':'2026-10-06','tool':'fixture','evidence':'local fixture'} for k in ('interpreter','repository','design-input','jira','github','xcode')}
        setup['jira']['status']='blocked';setup['github']['status']='blocked'
        self.write('setup-report.json',setup)
        self.assertEqual(self.s.begin('design')['phase'],'design')

    def test_equivalent_repository_symlink_is_accepted(self):
        alias=self.root/'repository-alias'
        alias.symlink_to(self.root,target_is_directory=True)
        self.profile['repository']=str(alias)
        self.write('project-profile.json',self.profile)
        self.assertEqual(self.s.begin('design')['phase'],'design')

    def test_different_repository_is_rejected(self):
        other=self.root/'other';other.mkdir()
        self.profile['repository']=str(other)
        self.write('project-profile.json',self.profile)
        with self.assertRaisesRegex(ValueError,'repository differs'):self.s.begin('design')

    def approval(self):
        self.docs();approve(self.s,{'approved':True,'approvedBy':'Project Owner','decisionSource':'user message','approvedAt':'2026-10-07','documentDigest':documentation_digest(self.s)})

    def test_setup_refresh_does_not_repeat_module_approval(self):
        self.approval()
        setup=json.loads((self.s.root/'setup-report.json').read_text());setup['jira']['checkedAt']='later'
        self.write('setup-report.json',setup);require_approval(self.s)

    def test_json_formatting_does_not_repeat_module_approval(self):
        self.approval()
        p=self.s.root/'module-plan.json';p.write_text(json.dumps(json.loads(p.read_text()),indent=4,sort_keys=True))
        require_approval(self.s)

    def test_changed_flow_requires_renewed_module_approval(self):
        self.approval();plan=json.loads((self.s.root/'module-plan.json').read_text())
        plan['modules'][0]['scope']='additional module behavior';self.write('module-plan.json',plan)
        with self.assertRaises(ValueError):require_approval(self.s)

    def test_execution_target_must_match_approved_scope(self):
        from module_contract import authorize
        self.approval();authorize(self.s,'jira','APP','jira.create')
        with self.assertRaises(ValueError):authorize(self.s,'jira','OTHER','jira.create')

    def test_visual_tolerances_validated_before_approval(self):
        self.docs();self.write('visual-criteria.json',{'SCR-ONE|light|en':{'channelTolerance':256,'maxMismatchFraction':0}})
        with self.assertRaisesRegex(ValueError,'visual tolerance'):documentation_digest(self.s)

    def test_visual_criteria_require_all_screen_modes(self):
        self.docs();self.write('visual-criteria.json',{})
        with self.assertRaisesRegex(ValueError,'coverage'):documentation_digest(self.s)

    def test_document_approval_requires_independent_review(self):
        self.docs();(self.s.root/'document-review.json').unlink()
        with self.assertRaisesRegex(ValueError,'Independent document review'):documentation_digest(self.s)

    def test_document_self_review_rejected(self):
        self.docs();r=json.loads((self.s.root/'document-review.json').read_text());r['reviewer']=r['producer'];self.write('document-review.json',r)
        with self.assertRaisesRegex(ValueError,'differ'):documentation_digest(self.s)

    def test_stale_document_review_rejected(self):
        self.docs();self.write('api-contracts.md','changed API contract')
        with self.assertRaisesRegex(ValueError,'stale'):documentation_digest(self.s)

    def test_unresolved_document_defects_rejected(self):
        self.docs();r=json.loads((self.s.root/'document-review.json').read_text());r['blockers']=['Missing nested icon geometry'];self.write('document-review.json',r)
        with self.assertRaisesRegex(ValueError,'unresolved'):documentation_digest(self.s)

    def test_review_timestamp_refresh_does_not_reapprove(self):
        self.approval();r=json.loads((self.s.root/'document-review.json').read_text());r['reviewedAt']='later';self.write('document-review.json',r)
        require_approval(self.s)

    def test_failed_review_criterion_rejected(self):
        self.docs();r=json.loads((self.s.root/'document-review.json').read_text());r['criteria']['test-quality']['status']='failed';self.write('document-review.json',r)
        with self.assertRaisesRegex(ValueError,'review failed'):documentation_digest(self.s)

    def test_implementation_completion_requires_render_evidence(self):
        from quality_policy import gate
        self.approval();self.s.db.execute("UPDATE phases SET status='passed' WHERE name='jira'")
        with self.assertRaises(FileNotFoundError):gate(self.s,'implementation')

    def test_overly_permissive_visual_threshold_rejected(self):
        self.docs();self.write('visual-criteria.json',{'SCR-ONE|light|en':{'channelTolerance':255,'maxMismatchFraction':1}})
        with self.assertRaisesRegex(ValueError,'visual tolerance'):documentation_digest(self.s)
