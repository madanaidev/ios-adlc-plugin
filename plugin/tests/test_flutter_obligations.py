"""Explicitly offline obligation graphs; no generated tests have executed."""
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
import test_flutter_requirement_evidence as fixtures
from adlc import atomic
from flutter_obligations import draft,audit,export,LAYERS


class ObligationTests(unittest.TestCase):
 def setUp(self):
  self.f=fixtures.RequirementEvidenceTests();self.f.setUp();f=self.f
  self.plan=draft(f.host.imported,f.requirements,f.srs);self.path=f.host.root/'obligations.json'
 def tearDown(self):self.f.tearDown()
 def run_audit(self):
  atomic(self.path,self.plan);return audit(self.f.host.imported,self.f.requirements,self.f.srs,self.path)
 def complete(self):
  for oid,o in self.plan['obligations'].items():
   o.update(category='interaction',interactionFamily='password-visibility',classificationReason='Explicit synthetic control contract',effectScope='session-local',sourceNodeIds=['1:1','1:2'])
   for kind,layer in o['layers'].items():
    layer.update(applicable=True,reason='Authored synthetic verification layer')
    for cid in layer['caseIds']:
     self.plan['cases'][cid].update(preconditions='Input contains a fixed secret value',testData='A known account value and focus state',
      stepsDetailed=['Enter the fixture input','Perform the specific visibility action'],expectedResults=[o['criterion'],'Assert value and state with the scenario oracle'],
      automationTarget='test/controls_test.dart::'+cid,boundaryOrFailurePlan='Exercise rapid transitions and assert the input survives')
  self.plan['proposedSrsModel']['openQuestions']=[]
 def test_every_criterion_has_distinct_screen_obligation_and_four_drafts(self):
  self.assertEqual(len(self.plan['obligations']),5);self.assertEqual(len(self.plan['cases']),20)
  self.assertIsNone(next(iter(self.plan['obligations'].values()))['category'])
  r=self.run_audit();self.assertFalse(r['obligationDefinitionsComplete']);self.assertFalse(r['executionVerified'])
 def test_stable_ids_survive_requirement_criterion_reordering(self):
  before=set(self.plan['obligations']);self.f.req['requirements'].reverse();self.f.req['requirements'][0]['acceptanceCriteria'].reverse();self.f.write()
  other=draft(self.f.host.imported,self.f.requirements,self.f.srs);self.assertEqual(before,set(other['obligations']))
 def test_changed_criterion_cannot_keep_obligation_identity(self):
  self.f.req['requirements'][0]['acceptanceCriteria'][0]+=' revised';self.f.write()
  with self.assertRaisesRegex(ValueError,'Stale obligation'):self.run_audit()
 def test_deleted_obligation_rejected(self):
  self.plan['obligations'].pop(next(iter(self.plan['obligations'])))
  with self.assertRaisesRegex(ValueError,'Every criterion'):self.run_audit()
 def test_relabelled_criterion_rejected(self):
  next(iter(self.plan['obligations'].values()))['criterion']='Unrelated behavior'
  with self.assertRaisesRegex(ValueError,'identity changed'):self.run_audit()
 def test_source_hash_rebinding_rejected(self):
  next(iter(self.plan['obligations'].values()))['sourceBinding']['sourceSha256']='f'*64
  with self.assertRaisesRegex(ValueError,'identity changed'):self.run_audit()
 def test_unknown_source_nodes_rejected(self):
  next(iter(self.plan['obligations'].values()))['sourceNodeIds']=['outside']
  with self.assertRaisesRegex(ValueError,'Unknown obligation'):self.run_audit()
 def test_full_authored_graph_still_needs_execution_and_review(self):
  self.complete();r=self.run_audit();self.assertTrue(r['obligationDefinitionsComplete']);self.assertEqual(r['status'],'needs-independent-obligation-review-and-execution')
  for key in ('implementationApproved','semanticOracleAcceptance','executionVerified','visualAcceptance','productionReady'):self.assertFalse(r[key])
 def test_automation_target_alias_rejected(self):
  self.complete();rows=list(self.plan['cases'].values());a,b=rows[0],rows[4];self.assertEqual(a['kind'],b['kind']);b['automationTarget']=' '+a['automationTarget']+'() '
  with self.assertRaisesRegex(ValueError,'Aliased automation'):self.run_audit()
 def test_inapplicable_layer_cannot_keep_cases(self):
  o=next(iter(self.plan['obligations'].values()));o['layers']['unit']['applicable']=False
  with self.assertRaisesRegex(ValueError,'Inapplicable layer'):self.run_audit()
 def test_required_layer_cannot_be_waived(self):
  self.complete();o=next(iter(self.plan['obligations'].values()));layer=o['layers']['native'];cid=layer['caseIds'][0];layer.update(applicable=False,reason='Waive device tests',caseIds=[]);self.plan['cases'].pop(cid)
  self.assertTrue(any('cannot be waived' in g['reason'] for g in self.run_audit()['gaps']))
 def test_empty_applicable_layer_is_gap(self):
  self.complete();o=next(iter(self.plan['obligations'].values()));layer=o['layers']['native'];self.plan['cases'].pop(layer['caseIds'][0]);layer['caseIds']=[]
  self.assertTrue(any('no concrete case' in g['reason'] for g in self.run_audit()['gaps']))
 def test_unlinked_case_cannot_inflate_counts(self):
  self.plan['cases']['UT-EXTRA']=copy.deepcopy(next(iter(self.plan['cases'].values())))
  with self.assertRaisesRegex(ValueError,'Unlinked test'):self.run_audit()
 def test_case_oracle_identity_rejected(self):
  next(iter(self.plan['cases'].values()))['requirementCriterion']='Other criterion'
  with self.assertRaisesRegex(ValueError,'oracle identity'):self.run_audit()
 def test_criterion_must_be_in_expected_results(self):
  self.complete();next(iter(self.plan['cases'].values()))['expectedResults']=['A different assertion']
  self.assertTrue(any('rendered case expected' in g['reason'] for g in self.run_audit()['gaps']))
 def test_srs_dangling_case_rejected(self):
  self.plan['proposedSrsModel']['screens'][0]['unitTestCases'].append('UT-UNKNOWN')
  with self.assertRaisesRegex(ValueError,'SRS case IDs'):self.run_audit()
 def test_missing_srs_screen_rejected(self):
  self.plan['proposedSrsModel']['screens'][0]['screenId']='UNKNOWN'
  with self.assertRaisesRegex(ValueError,'screen coverage'):self.run_audit()
 def test_non_session_effect_cannot_be_closed_by_planning(self):
  self.complete();next(iter(self.plan['obligations'].values()))['effectScope']='remote'
  r=self.run_audit();self.assertFalse(r['obligationDefinitionsComplete']);self.assertTrue(any(g.get('scope')=='remote' for g in r['gaps']))
 def test_observed_interaction_cannot_be_disguised_as_layout(self):
  self.complete()
  for o in self.plan['obligations'].values():o.update(category='layout',interactionFamily=None,effectScope='not-applicable')
  r=self.run_audit();self.assertTrue(any('Observed interaction' in g['reason'] for g in r['gaps']))
 def test_unsupported_category_remains_gap(self):
  self.complete();next(iter(self.plan['obligations'].values())).update(category='other',interactionFamily=None)
  self.assertTrue(any('Unsupported' in g['reason'] for g in self.run_audit()['gaps']))
 def test_missing_source_elements_reported(self):
  self.complete()
  for o in self.plan['obligations'].values():o['sourceNodeIds']=['1:2']
  self.assertTrue(any('Source elements' in g['reason'] for g in self.run_audit()['gaps']))
 def test_source_candidates_are_not_actual_bindings(self):
  r=self.run_audit();self.assertTrue(any('bindings missing' in g['reason'] for g in r['gaps']))
 def test_export_does_not_overwrite(self):
  with self.assertRaisesRegex(ValueError,'Preserve existing'):export(self.plan,self.f.host.root)
 def test_plan_cannot_inject_approval_flag(self):
  self.plan['implementationApproved']=True
  with self.assertRaises(ValueError):self.run_audit()
 def test_cli_draft_and_audit_return_two(self):
  runner=str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py');out=self.f.host.root/'draft'
  base=['--import-root',str(self.f.host.imported),'--requirements',str(self.f.requirements),'--srs-model',str(self.f.srs)]
  result=subprocess.run([sys.executable,runner,'obligation-plan-draft',*base,'--output',str(out)],capture_output=True,text=True)
  self.assertEqual(result.returncode,2,result.stderr);auditfile=self.f.host.root/'audit.json'
  result=subprocess.run([sys.executable,runner,'obligation-plan-audit',*base,'--plan',str(out/'verification-plan.json'),'--out',str(auditfile)],capture_output=True,text=True)
  self.assertEqual(result.returncode,2,result.stderr);self.assertFalse(json.loads(auditfile.read_text())['executionVerified'])
 def two_screens(self):
  from PIL import Image
  from flutter_adapter import sha
  f=self.f;views=f.host.imported/'evidence/views';tree=copy.deepcopy(f.host.tree);tree['id']='2:1';tree['children'][0]['id']='2:2'
  atomic(views/'2-1.json',{'nodeId':'2:1','tree':tree});Image.new('RGB',(100,100),'white').save(views/'2-1.png')
  atomic(f.host.imported/'design-model.json',{'screens':[{'id':'S','name':'First','figmaNodeId':'1:1'},{'id':'T','name':'Second','figmaNodeId':'2:1'}]})
  atomic(f.host.imported/'import-receipt.json',{'archiveSha256':'a'*64,'files':{'views/'+p.name:sha(p) for p in views.iterdir()}})
  f.req['requirements'][0]['screens']=['S','T'];second=copy.deepcopy(f.model['screens'][0]);second['screenId']='T';f.model['screens'].append(second);f.write()
  self.plan=draft(f.host.imported,f.requirements,f.srs)
 def test_multi_screen_criteria_get_separate_obligations(self):
  self.two_screens();self.assertEqual(len(self.plan['obligations']),10);self.assertEqual(len(self.plan['cases']),40)
  rows=list(self.plan['obligations'].values());self.assertEqual({r['screenId'] for r in rows},{'S','T'})
  self.assertEqual(len({c['screenId']+'::'+c['requirementCriterion'] for c in self.plan['cases'].values()}),10)
 def test_cross_screen_source_citation_needs_explicit_rationale(self):
  self.two_screens();r=self.run_audit();self.assertTrue(any('cross-screen source' in g['reason'] for g in r['gaps']))
  self.assertTrue(all(not o['sourceNodeCandidates'] for o in self.plan['obligations'].values() if o['screenId']=='T'))
 def test_optional_unit_layer_can_be_explicitly_inapplicable(self):
  self.complete();o=next(iter(self.plan['obligations'].values()));o.update(category='layout',interactionFamily=None,effectScope='not-applicable')
  layer=o['layers']['unit'];cid=layer['caseIds'][0];layer.update(applicable=False,reason='No separate unit of logic for this declared layout criterion',caseIds=[])
  self.plan['cases'].pop(cid);self.plan['proposedSrsModel']['screens'][0]['unitTestCases'].remove(cid)
  r=self.run_audit();self.assertTrue(r['obligationDefinitionsComplete']);self.assertFalse(r['semanticOracleAcceptance'])
 def test_cli_complete_authored_graph_still_returns_two(self):
  self.complete();atomic(self.path,self.plan);out=self.f.host.root/'complete-audit.json'
  cmd=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py'),'obligation-plan-audit']
  for k,v in {'import-root':self.f.host.imported,'requirements':self.f.requirements,'srs-model':self.f.srs,'plan':self.path,'out':out}.items():cmd.extend(['--'+k,str(v)])
  result=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(result.returncode,2,result.stderr)
  r=json.loads(out.read_text());self.assertTrue(r['obligationDefinitionsComplete']);self.assertFalse(r['executionVerified'])

 def test_jira_previews_group_by_requirement_and_never_authorize_writes(self):
  from flutter_obligations import story_previews
  p=story_previews(self.plan);self.assertEqual(len(p['stories']),1);s=p['stories'][0]
  self.assertEqual(len(s['obligationIds']),5);self.assertEqual(len(s['testSubtasks']['ui']),5)
  for k in ('jiraWriteAuthorized','branchAllowed','implementationApproved'):self.assertFalse(s[k])
  self.assertIsNone(s['jiraKey']);self.assertIsNone(s['branchName'])
 def test_cross_screen_preview_does_not_lose_criterion_context(self):
  from flutter_obligations import story_previews
  self.two_screens();s=story_previews(self.plan)['stories'][0];self.assertEqual(s['screenIds'],['S','T']);self.assertEqual(len(s['obligationIds']),10)
 def test_export_includes_srs_cases_and_local_story_previews(self):
  out=self.f.host.root/'export';export(self.plan,out)
  s=json.loads((out/'srs-model-draft.json').read_text());self.assertEqual(s,self.plan['proposedSrsModel'])
  self.assertFalse(json.loads((out/'jira-story-previews.json').read_text())['jiraWriteAuthorized'])

 def test_observed_source_cannot_be_replaced_by_a_rationale(self):
  self.f.req['requirements'][0]['source']['figmaNodeId']='absent';self.f.write();self.plan=draft(self.f.host.imported,self.f.requirements,self.f.srs);self.complete()
  for o in self.plan['obligations'].values():o['crossScreenRationale']='A caller-authored rationale'
  self.assertTrue(any('must exist in imported' in g['reason'] for g in self.run_audit()['gaps']))
 def test_requirement_id_type_relationship_is_checked(self):
  self.f.req['requirements'][0]['type']='business_rule';self.f.write()
  with self.assertRaisesRegex(ValueError,'ID/type mismatch'):draft(self.f.host.imported,self.f.requirements,self.f.srs)
