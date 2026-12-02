import hashlib,json,sys,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore,digest
from story_lifecycle import begin,verify,deliver,repair,status,all_delivered


class StoryLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.repo=self.root/'repo';self.repo.mkdir()
        self.s=RunStore(self.root/'run');self.s.init('https://www.figma.com/design/ABC/Fixture',self.repo)
        self.s.db.execute("UPDATE phases SET status='passed' WHERE name='jira'")
        self.s.db.execute("UPDATE phases SET status='running',nonce='root-attempt' WHERE name='implementation'")
        self.item={'branchName':'codex/one','screenIds':['S'],'requirementIds':['FR'],'testSubtasks':{k:[{'caseId':k+'1','automationName':'test_'+k}] for k in ('unit','ui')}}
        self.write('jira-story-details.json',{'P1':self.item,'P2':dict(self.item,branchName='codex/two')})
        self.branch='codex/one';self.head='baseline';self.dirty=''
        def read_git(repo,*args):
            if args==('branch','--show-current'):return self.branch
            if args==('status','--porcelain'):return self.dirty
            if args==('rev-parse','HEAD'):return self.head
            return ''
        for p in (patch('quality_policy.require_approval'),patch.object(self.s,'check_outputs'),patch('story_lifecycle.git',side_effect=read_git)):
            p.start();self.addCleanup(p.stop)
        self.s.confirmed_receipt=lambda *args: None # Synthetic journal fixture, never a live PR.
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def write(self,name,data):(self.s.root/name).write_text(json.dumps(data))
    def verification_files(self):
        for name in ('visual-report.json','render-audit.json','behavior-review.json','qa-test-results.json','unit-tests-quality-review.json','ui-tests-quality-review.json','design-trace.json'):self.write(name,{'fixtureOnly':True})
        for kind,name,body in [('implementation','App.swift','class App {}'),('unit-tests','Unit.swift','func test_unit() { XCTAssertEqual(sut.value, 4) }'),('ui-tests','UI.swift','let app = XCUIApplication(); func test_ui() { app.launch(); app.buttons["Go"].tap(); XCTAssertTrue(app.staticTexts["Destination"].exists) }')]:
            (self.repo/name).write_text(body)
            self.write(kind+'.json',{'kind':kind,'entries':[{'path':name,'sha256':digest(self.repo/name),'testIds':[] if kind=='implementation' else [('Unit/' if kind=='unit-tests' else 'UI/')+('test_unit' if kind=='unit-tests' else 'test_ui')]}]})
        source=hashlib.sha256(''.join(digest(self.s.root/(n+'.json')) for n in ('implementation','unit-tests','ui-tests')).encode()).hexdigest()
        self.write('xcode-receipt.json',{'sourceDigest':source})
    def checked_verify(self,error=None):
        with patch('native_receipt.validate',side_effect=error),patch('fidelity_contract.visual_acceptance'),patch('design_trace.validate'),patch('behavior_audit.validate'),patch('test_quality_review.validate'),patch('project_qa.execution'):
            return verify(self.s,'P1')
    def test_branch_must_exist_before_work_and_only_one_story_active(self):
        self.branch='main'
        with self.assertRaisesRegex(ValueError,'approved story branch'):begin(self.s,'P1')
        self.branch='codex/one';begin(self.s,'P1');self.branch='codex/two'
        with self.assertRaisesRegex(ValueError,'active story'):begin(self.s,'P2')
    def test_dirty_branch_cannot_start(self):
        self.dirty=' M App.swift'
        with self.assertRaisesRegex(ValueError,'start clean'):begin(self.s,'P1')
    def test_missing_native_case_or_failed_gate_does_not_verify(self):
        begin(self.s,'P1');self.verification_files()
        with self.assertRaisesRegex(ValueError,'native failure'):self.checked_verify(ValueError('native failure'))
        self.assertEqual(status(self.s)['P1']['status'],'active')
        manifest=json.loads((self.s.root/'ui-tests.json').read_text());manifest['entries'][0]['testIds']=[];self.write('ui-tests.json',manifest)
        with self.assertRaisesRegex(ValueError,'cases missing'):self.checked_verify()
    def test_full_story_lease_verification_commit_delivery_and_next_story(self):
        begin(self.s,'P1');self.verification_files();self.checked_verify()
        delivery={'headCommit':'commit-one','branch':'codex/one','prUrl':'https://example.test/pr/1','prReceipt':{'environment':'live','url':'https://example.test/pr/1'},'ciChecks':[{'status':'passed','headCommit':'commit-one','url':'https://example.test/ci/1'}]}
        with self.assertRaisesRegex(ValueError,'verified story commit'):deliver(self.s,'P1',delivery)
        self.head='commit-one'
        def tree(argv,**kwargs):return SimpleNamespace(returncode=0,stdout=b'old fixture' if argv[-1].startswith('baseline:') else (self.repo/argv[-1].split(':',1)[1]).read_bytes())
        with patch('story_lifecycle.subprocess.run',side_effect=tree),patch('story_lifecycle.remote_pr',return_value={'syntheticFixture':True}):deliver(self.s,'P1',delivery)
        self.assertEqual(status(self.s)['P1']['status'],'delivered')
        self.branch='codex/two';begin(self.s,'P2')
        with self.assertRaisesRegex(ValueError,'Every Jira story'):all_delivered(self.s)
    def test_changed_evidence_requires_explicit_repair(self):
        begin(self.s,'P1');self.verification_files();self.checked_verify();self.head='commit-one'
        self.write('visual-report.json',{'changed':True})
        with self.assertRaisesRegex(ValueError,'evidence changed'):deliver(self.s,'P1',{})
        repair(self.s,'P1','New source requires recapture/retest');self.assertEqual(status(self.s)['P1']['status'],'active')
    def test_prior_story_snapshots_survive_current_artifact_replacement(self):
        begin(self.s,'P1');self.verification_files();self.checked_verify()
        self.s.db.execute("UPDATE story_work SET status='delivered' WHERE id='P1'") # Synthetic completed state only.
        self.write('jira-story-details.json',{'P1':self.item})
        self.write('visual-report.json',{'nextStoryEvidence':True})
        all_delivered(self.s)
        entry=status(self.s)['P1']['evidenceSnapshots']['visual-report.json']
        self.s.safe_path(entry['path']).write_text('changed snapshot')
        with self.assertRaisesRegex(ValueError,'snapshot changed'):all_delivered(self.s)
    def test_provider_head_and_ci_are_read_back(self):
        from story_lifecycle import remote_pr
        data={'url':'https://example.test/pr/1','headRefOid':'abc','headRefName':'codex/one','statusCheckRollup':[{'conclusion':'SUCCESS'}]}
        def response():return SimpleNamespace(returncode=0,stdout=json.dumps(data))
        with patch('story_lifecycle.subprocess.run',side_effect=lambda *a,**k:response()):
            remote_pr(data['url'],'abc','codex/one')
            with self.assertRaisesRegex(ValueError,'head differs'):remote_pr(data['url'],'stale','codex/one')
            data['statusCheckRollup'][0]['conclusion']='SKIPPED'
            with self.assertRaisesRegex(ValueError,'Actual PR CI'):remote_pr(data['url'],'abc','codex/one')
    def test_mcp_host_adapter_is_supported_without_gh(self):
        from story_lifecycle import remote_pr
        class Connector:
            environment='live';read_tool='fixture-only-read-tool'
            def read_pr(self,url):return {'url':url,'headRefOid':'abc','headRefName':'codex/one','statusCheckRollup':[{'conclusion':'SUCCESS'}]}
        connector=Connector();remote_pr('https://example.test/pr/1','abc','codex/one',connector)
        connector.environment='test'
        with self.assertRaisesRegex(ValueError,'Authenticated live'):remote_pr('https://example.test/pr/1','abc','codex/one',connector)
