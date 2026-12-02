import sys,unittest,tempfile,json,hashlib,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from test_quality_review import validate,CRITERIA
from test_source_quality import methods,body_signature

class Store:
    def __init__(self,root):self.root=root
    def safe_path(self,name):return self.root/name
    def snapshot(self):return {'input':{'repository':str(self.root/'repo')}}

class TestQualityReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.store=Store(self.root);repo=self.root/'repo';repo.mkdir()
        (repo/'Login.swift').write_text('class Login { var isAuthenticated = false }')
        (repo/'LoginTests.swift').write_text('func testRejectedLogin() { XCTAssertFalse(sut.isAuthenticated) }')
        self.subject={'path':'Login.swift','sha256':hashlib.sha256((repo/'Login.swift').read_bytes()).hexdigest()}
        digest=hashlib.sha256((repo/'LoginTests.swift').read_bytes()).hexdigest()
        self.write('unit-tests.json',{'kind':'unit-tests','entries':[{'path':'LoginTests.swift','sha256':digest,'testIds':['LoginTests/testRejectedLogin']}]})
        self.write('implementation.json',{'entries':[self.subject]})
        self.write('edge-case-matrix.json',{'syntheticUnitFixture':True})
        self.write('jira-story-details.json',{'LOGIN':{'testSubtasks':{'unit':[{'caseId':'LOGIN-401','automationName':'testRejectedLogin'}]}}})
        self.review={'producer':'fixture-producer','reviewer':'fixture-reviewer','reviewedAt':'synthetic-test-time','status':'passed','blockers':[],'inputHashes':{n:hashlib.sha256((self.root/n).read_bytes()).hexdigest() for n in ('unit-tests.json','jira-story-details.json','edge-case-matrix.json','implementation.json')},'testSourceHashes':{'LoginTests.swift':digest},'cases':{'LOGIN-401':{'testId':'LoginTests/testRejectedLogin','subjectEvidence':self.subject,'criteria':{k:{'status':'passed','evidence':'Synthetic unit fixture validates '+k+'; not a native execution'} for k in CRITERIA}}}}
        body=methods((repo/'LoginTests.swift').read_text())['testRejectedLogin']
        self.review['cases']['LOGIN-401']['codeBindings']={'path':'LoginTests.swift','bodySha256':body_signature(body),'oracleSnippet':'XCTAssertFalse(sut.isAuthenticated)'}
        self.save()
    def tearDown(self):self.tmp.cleanup()
    def write(self,name,data):(self.root/name).write_text(json.dumps(data))
    def save(self):self.write('unit-tests-quality-review.json',self.review)
    def test_synthetic_review_contract(self):self.assertTrue(validate(self.store,'unit-tests'))
    def test_self_review_rejected(self):
        self.review['reviewer']=self.review['producer'];self.save()
        with self.assertRaisesRegex(ValueError,'differ'):validate(self.store,'unit-tests')
    def test_generic_pass_rubric_without_source_binding_rejected(self):
        del self.review['cases']['LOGIN-401']['codeBindings'];self.save()
        with self.assertRaisesRegex(ValueError,'exact test body'):validate(self.store,'unit-tests')
    def test_invented_oracle_not_in_source_rejected(self):
        self.review['cases']['LOGIN-401']['codeBindings']['oracleSnippet']='XCTAssertTrue(sut.loggedIn)';self.save()
        with self.assertRaisesRegex(ValueError,'actual XCTest source'):validate(self.store,'unit-tests')
    def test_changed_case_definition_invalidates_review(self):
        self.write('jira-story-details.json',{'changed':True})
        with self.assertRaisesRegex(ValueError,'Stale'):validate(self.store,'unit-tests')
    def test_changed_test_source_invalidates_review(self):
        (self.root/'repo/LoginTests.swift').write_text('func testRejectedLogin() { XCTAssertTrue(true) }')
        with self.assertRaisesRegex(ValueError,'stale quality evidence'):validate(self.store,'unit-tests')
    def test_wrong_scenario_test_rejected(self):
        self.review['cases']['LOGIN-401']['testId']='LoginTests/testProductDecoder';self.save()
        with self.assertRaisesRegex(ValueError,'automation differs'):validate(self.store,'unit-tests')
    def test_missing_oracle_rubric_rejected(self):
        del self.review['cases']['LOGIN-401']['criteria']['observable-oracle'];self.save()
        with self.assertRaisesRegex(ValueError,'rubric'):validate(self.store,'unit-tests')
    def test_subject_outside_production_manifest_rejected(self):
        self.review['cases']['LOGIN-401']['subjectEvidence']={'path':'Unrelated.swift','sha256':'abc'};self.save()
        with self.assertRaisesRegex(ValueError,'production implementation'):validate(self.store,'unit-tests')
