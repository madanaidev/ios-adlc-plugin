import copy,json,hashlib,unittest
import test_quality_policy as fixtures
from project_qa import RISKS,BASE,UNIT_RISKS,plan,runtime,execution,enabled,pointer
from extract_qa_candidates import extract
from quality_policy import document_names,enable

class ProjectQATests(unittest.TestCase):
    def setUp(self):
        self.f=fixtures.QualityPolicyTests();self.f.setUp();self.f.docs();self.s=self.f.s
        self.data={'environment':'qa','databaseTarget':'isolated-fixture-db','seedCommand':'fixture seed','resetCommand':'fixture reset','migrationCommand':'fixture migration','isolationPolicy':'dedicated unit fixture','secretPolicy':'no real users','productionSeedAllowed':False,'datasets':{'products':{'entity':'product','keyField':'id','decisionSource':'synthetic test fixture','records':[{'values':{'id':'item-001','name':'Exact copy'},'provenance':{'id':{'kind':'synthetic','reason':'stable test identity','decisionSource':'fixture'},'name':{'kind':'observed','screenId':'SCR-ONE','nodeId':'1:2','sourceText':'Exact copy'}}}]}},'endpoints':{'catalog':{'method':'GET','path':'/catalog','decisionSource':'fixture','clientContract':{'model':'FixtureDTO','decoder':'JSONDecoder','sourcePath':'FixtureDTO.swift','unitCaseIds':['UT-CASE-malformed-response']},'responseSchema':{'type':'object','required':['name'],'properties':{'name':{'type':'string'}}},'assertions':[{'pointer':'/name','equals':'Exact copy','recordId':'products|item-001','field':'name'}]}},'screens':{'SCR-ONE':{'mode':'api','endpointIds':['catalog'],'recordIds':['products|item-001'],'fieldBindings':[{'nodeId':'1:2','endpointId':'catalog','pointer':'/name','recordId':'products|item-001','field':'name'}]}}}
        risks=BASE|{'navigation','rapid-tap','loading','empty','timeout','network-error','unauthorized','malformed-response','retry-cancellation'}
        details=json.loads((self.s.root/'jira-story-details.json').read_text());base=details['PLAN-1']['testSubtasks']['ui'][0];self.cases=[]
        entries={}
        for risk in RISKS:
            entry={'applicable':risk in risks,'reason':'fixture scope evaluation'}
            if risk in risks:
                c=copy.deepcopy(base);c.update(caseId='CASE-'+risk,automationName='test_'+risk.replace('-','_'),categories=[risk],scenario='Fixture scenario for '+risk,riskAssertions={risk:'Specific fixture oracle for '+risk});self.cases.append(c);entry['caseIds']=[c['caseId']]
            entries[risk]=entry
        unit=[]
        for case in self.cases:
            if case['categories'][0] in UNIT_RISKS:
                c=copy.deepcopy(case);c['caseId']='UT-'+c['caseId'];unit.append(c)
                entries[c['categories'][0]]['caseIds'].append(c['caseId'])
        details['PLAN-1']['testSubtasks']={'unit':unit,'ui':self.cases};self.write('jira-story-details.json',details)
        self.matrix={'screens':{'SCR-ONE':{'risks':entries}}};self.save()
    def tearDown(self):self.f.tearDown()
    def write(self,name,value):self.f.write(name,value)
    def save(self):self.write('qa-data-plan.json',self.data);self.write('edge-case-matrix.json',self.matrix)
    def evidence(self,name,value):
        self.write(name,value);return {'path':name,'sha256':hashlib.sha256((self.s.root/name).read_bytes()).hexdigest()}
    def receipt(self):
        self.write('implementation.json',{'kind':'implementation','entries':[]})
        r={'implementationSha256':hashlib.sha256((self.s.root/'implementation.json').read_bytes()).hexdigest(),'planSha256':hashlib.sha256((self.s.root/'qa-data-plan.json').read_bytes()).hexdigest(),'environment':'qa','databaseTarget':'isolated-fixture-db','fixtureOnly':False,'endpoints':{'catalog':{'status':'passed','httpStatus':200,'responseEvidence':self.evidence('response.json',{'name':'Exact copy'}),'requestEvidence':self.evidence('request.json',{'method':'GET','path':'/catalog','databaseTarget':'isolated-fixture-db'})}}}
        for k in ('migrationEvidence','seedEvidence','resetEvidence','isolationEvidence'):r[k]=self.evidence(k+'.json',{'syntheticUnitFixture':True})
        model=self.s.snapshot()['input']['repository']
        from pathlib import Path
        model=Path(model)/'FixtureDTO.swift';model.write_text('struct FixtureDTO: Decodable { let name: String }')
        r['endpoints']['catalog']['clientContract']={'runner':'xcodebuild','status':'passed','fixtureOnly':False,'model':'FixtureDTO','decoder':'JSONDecoder','responseSha256':r['endpoints']['catalog']['responseEvidence']['sha256'],'sourceEvidence':{'path':'FixtureDTO.swift','sha256':hashlib.sha256(model.read_bytes()).hexdigest()},'executionEvidence':self.evidence('native-decoder.json',{'syntheticUnitFixture':True,'notNativeExecution':True,'children':[{'nodeType':'Test Case','nodeIdentifier':'FixtureTests/test_malformed_response','result':'Passed'}]}),'testIds':['FixtureTests/test_malformed_response']}
        r['databaseEvidence']=self.evidence('database.json',{'datasets':{'products':[{'id':'item-001','name':'Exact copy'}]}});self.write('qa-data-receipt.json',r);return r
    def test_valid_plan(self):plan(self.s)
    def test_extract_exact_candidates(self):
        candidates=extract(self.s);self.assertEqual(candidates['candidates'][0]['sourceText'],'Exact copy');self.assertFalse(candidates['productionSeedAllowed']);self.assertEqual(candidates['candidates'][0]['classification'],'unclassified')
    def test_production_seed_rejected(self):
        self.data['productionSeedAllowed']=True;self.save()
        with self.assertRaisesRegex(ValueError,'exclude production'):plan(self.s)
    def test_source_copy_substitution_rejected(self):
        self.data['datasets']['products']['records'][0]['provenance']['name']['sourceText']='invented';self.save()
        with self.assertRaisesRegex(ValueError,'differs from source'):plan(self.s)
    def test_missing_provenance_rejected(self):
        del self.data['datasets']['products']['records'][0]['provenance']['id'];self.save()
        with self.assertRaisesRegex(ValueError,'provenance'):plan(self.s)
    def test_duplicate_record_rejected(self):
        self.data['datasets']['products']['records']*=2;self.save()
        with self.assertRaisesRegex(ValueError,'unique'):plan(self.s)
    def test_missing_screen_rejected(self):
        self.data['screens']={};self.save()
        with self.assertRaisesRegex(ValueError,'screen coverage'):plan(self.s)
    def test_seed_oracle_mismatch(self):
        self.data['endpoints']['catalog']['assertions'][0]['equals']='wrong';self.save()
        with self.assertRaisesRegex(ValueError,'oracle differs'):plan(self.s)
    def test_missing_risk_decision(self):
        del self.matrix['screens']['SCR-ONE']['risks']['inventory'];self.save()
        with self.assertRaisesRegex(ValueError,'Every screen risk'):plan(self.s)
    def test_required_risk_cannot_be_waived(self):
        self.matrix['screens']['SCR-ONE']['risks']['timeout']['applicable']=False;self.save()
        with self.assertRaisesRegex(ValueError,'cannot be waived'):plan(self.s)
    def test_no_blanket_test_category_without_oracle(self):
        details=json.loads((self.s.root/'jira-story-details.json').read_text());del details['PLAN-1']['testSubtasks']['ui'][0]['riskAssertions'];self.write('jira-story-details.json',details)
        with self.assertRaisesRegex(ValueError,'setup/oracle'):plan(self.s)
    def test_unknown_case_rejected(self):
        self.matrix['screens']['SCR-ONE']['risks']['render']['caseIds']=['unknown'];self.save()
        with self.assertRaisesRegex(ValueError,'Unknown edge'):plan(self.s)
    def test_synthetic_runtime_fixture_passes_contract_only(self):self.receipt();runtime(self.s)
    def test_wrong_persisted_rows_rejected(self):
        r=self.receipt();r['databaseEvidence']=self.evidence('database.json',{'datasets':{}});self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'Persisted QA rows'):runtime(self.s)
    def test_api_value_mismatch_rejected(self):
        r=self.receipt();r['endpoints']['catalog']['responseEvidence']=self.evidence('response.json',{'name':'wrong'});r['endpoints']['catalog']['clientContract']['responseSha256']=r['endpoints']['catalog']['responseEvidence']['sha256'];self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'response differs'):runtime(self.s)
    def test_api_schema_failure_rejected(self):
        r=self.receipt();r['endpoints']['catalog']['responseEvidence']=self.evidence('response.json',{'name':123});self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'schema fails'):runtime(self.s)
    def test_mock_receipt_rejected(self):
        r=self.receipt();r['fixtureOnly']=True;self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'Real isolated'):runtime(self.s)
    def test_stale_seed_receipt_rejected(self):
        self.receipt();self.data['secretPolicy']='updated';self.save()
        with self.assertRaisesRegex(ValueError,'Stale QA seed'):runtime(self.s)
    def test_policy_upgrade_adds_consolidated_documents(self):
        self.assertFalse(enabled(self.s));enable(self.s,version=3);self.assertTrue(enabled(self.s));self.assertIn('qa-data-plan.json',document_names(self.s))
    def test_execution_requires_all_cases_and_current_hashes(self):
        self.write('implementation.json',{'kind':'implementation','entries':[]});self.write('ui-tests.json',{'entries':[{'testIds':['UITests/'+c['automationName'] for c in self.cases]}]})
        report={'inputHashes':{n:hashlib.sha256((self.s.root/n).read_bytes()).hexdigest() for n in ('implementation.json','edge-case-matrix.json','qa-data-plan.json','jira-story-details.json','ui-tests.json')},'ui':{c['caseId']:{'testId':'UITests/'+c['automationName'],'status':'passed','executionEvidence':self.evidence(c['caseId']+'.json',{'unitFixture':True})} for c in self.cases}}
        self.write('qa-test-results.json',report);execution(self.s,'ui')
        report['ui'].pop(self.cases[0]['caseId']);self.write('qa-test-results.json',report)
        with self.assertRaisesRegex(ValueError,'coverage mismatch'):execution(self.s,'ui')

    def test_missing_screen_api_field_mapping(self):
        self.data['screens']['SCR-ONE']['fieldBindings']=[];self.save()
        with self.assertRaisesRegex(ValueError,'omitted from API binding'):plan(self.s)
    def test_wrong_screen_api_pointer(self):
        self.data['screens']['SCR-ONE']['fieldBindings'][0]['pointer']='/wrong';self.save()
        with self.assertRaisesRegex(ValueError,'exact API seed assertion'):plan(self.s)
    def test_unit_risk_cannot_use_only_ui_case(self):
        entry=self.matrix['screens']['SCR-ONE']['risks']['rapid-tap'];entry['caseIds']=[entry['caseIds'][0]];self.save()
        with self.assertRaisesRegex(ValueError,'needs unit test'):plan(self.s)
    def test_unsupported_api_schema_rejected(self):
        self.data['endpoints']['catalog']['responseSchema']={'type':'invalid'};self.save()
        with self.assertRaisesRegex(ValueError,'Invalid API response schema'):plan(self.s)

    def test_negative_array_pointer_rejected(self):
        with self.assertRaisesRegex(ValueError,'array JSON pointer'):pointer([1,2],'/-1')
    def test_duplicate_normalized_automation_rejected(self):
        d=json.loads((self.s.root/'jira-story-details.json').read_text());cases=d['PLAN-1']['testSubtasks']['ui'];cases[1]['automationName']=cases[0]['automationName']+'()';self.write('jira-story-details.json',d)
        with self.assertRaisesRegex(ValueError,'Duplicate QA'):plan(self.s)
    def test_stale_backend_implementation_rejected(self):
        self.receipt();self.write('implementation.json',{'kind':'implementation','entries':[{'changed':True}]})
        with self.assertRaisesRegex(ValueError,'Stale QA API implementation'):runtime(self.s)

    def test_root_json_pointer_supported(self):self.assertEqual(pointer('value',''),'value')
    def test_invalid_pointer_escape_rejected(self):
        with self.assertRaisesRegex(ValueError,'Invalid JSON pointer'):pointer({'x~2':'value'},'/x~2')
    def test_changed_case_definition_invalidates_execution(self):
        self.write('implementation.json',{'kind':'implementation','entries':[]});self.write('ui-tests.json',{'entries':[{'testIds':['UITests/'+c['automationName'] for c in self.cases]}]})
        report={'inputHashes':{n:hashlib.sha256((self.s.root/n).read_bytes()).hexdigest() for n in ('implementation.json','edge-case-matrix.json','qa-data-plan.json','jira-story-details.json','ui-tests.json')},'ui':{c['caseId']:{'testId':'UITests/'+c['automationName'],'status':'passed','executionEvidence':self.evidence(c['caseId']+'.json',{'unitFixture':True})} for c in self.cases}}
        self.write('qa-test-results.json',report);execution(self.s,'ui')
        details=json.loads((self.s.root/'jira-story-details.json').read_text());details['PLAN-1']['testSubtasks']['ui'][0]['scenario']='Changed meaningful test setup';self.write('jira-story-details.json',details)
        with self.assertRaisesRegex(ValueError,'Stale QA execution'):execution(self.s,'ui')

    def test_api_schema_only_cannot_pass_native_gate(self):
        r=self.receipt();del r['endpoints']['catalog']['clientContract'];self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'Native consumer'):runtime(self.s)
    def test_native_sample_must_be_actual_response(self):
        r=self.receipt();r['endpoints']['catalog']['clientContract']['responseSha256']='0'*64;self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'sample differs'):runtime(self.s)
    def test_endpoint_must_plan_native_decoder_case(self):
        self.data['endpoints']['catalog']['clientContract']['unitCaseIds']=[];self.save()
        with self.assertRaisesRegex(ValueError,'Native decoder cases'):plan(self.s)
    def test_changed_client_source_invalidates_receipt(self):
        r=self.receipt()
        from pathlib import Path
        (Path(self.s.snapshot()['input']['repository'])/'FixtureDTO.swift').write_text('changed')
        with self.assertRaisesRegex(ValueError,'stale quality evidence'):runtime(self.s)

    def test_failed_native_decoder_cannot_pass_api_gate(self):
        r=self.receipt();r['endpoints']['catalog']['clientContract']['executionEvidence']=self.evidence('native-failed.json',{'nodeType':'Test Case','nodeIdentifier':'FixtureTests/test_malformed_response','result':'Failed'});self.write('qa-data-receipt.json',r)
        with self.assertRaisesRegex(ValueError,'parsed xcresult'):runtime(self.s)
