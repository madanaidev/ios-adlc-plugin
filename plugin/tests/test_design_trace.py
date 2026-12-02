import copy,json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from design_trace import validate
from fidelity_contract import file_hash


class DesignTraceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        class Store:
            def __init__(self,root):self.root=root
            def safe_path(self,name):return self.root/name
        self.s=Store(self.root)
        self.node={'id':'N1','systemChrome':False,'copy':'Exact title','typography':{'size':25},'frame':{'x':1,'y':2,'w':30,'h':40},'appearance':{}}
        self.write('design-blueprint.json',{'screens':{'S':{'nodes':[self.node]}}})
        self.write('screen-specifications.json',{'S':{'components':[{'id':'C'}],'acceptanceCriteria':[{'id':'AC','componentIds':['C']}]}})
        self.write('requirements.json',{'requirements':[{'id':'FR','screens':['S']}]})
        self.write('qa-data-plan.json',{'screens':{'S':{'fieldBindings':[]}}})
        self.write('jira-story-details.json',{'P':{'screenIds':['S'],'requirementIds':['FR'],'testSubtasks':{'ui':[{'caseId':'UI','screenIds':['S'],'componentIds':['C'],'acceptanceCriteriaIds':['AC']}]}}})
        self.entry={'status':'specified','componentId':'C','requirementIds':['FR'],'acceptanceCriteriaIds':['AC'],'storyIds':['P'],'uiCaseIds':['UI'],'contentKind':'static','binding':'Exact design copy','sourceProperties':{k:v for k,v in self.node.items() if k not in ('id','systemChrome')}}
        self.trace={'inputHashes':{n:file_hash(self.s.safe_path(n)) for n in ('design-blueprint.json','requirements.json','screen-specifications.json','jira-story-details.json','qa-data-plan.json')},'screens':{'S':{'N1':self.entry}}};self.save()
    def tearDown(self):self.tmp.cleanup()
    def write(self,name,data):(self.root/name).write_text(json.dumps(data))
    def save(self):self.write('design-trace.json',self.trace)
    def test_leaf_trace_passes(self):validate(self.s)
    def test_omitted_minor_element_blocks(self):
        self.trace['screens']['S']={};self.save()
        with self.assertRaisesRegex(ValueError,'source elements'):validate(self.s)
    def test_invented_typography_and_copy_block(self):
        self.entry['sourceProperties']['copy']='Generic title';self.save()
        with self.assertRaisesRegex(ValueError,'properties differ'):validate(self.s)
    def test_unknown_story_test_link_blocks(self):
        self.entry['uiCaseIds']=['unrelated'];self.save()
        with self.assertRaisesRegex(ValueError,'UI case'):validate(self.s)
    def test_unresolved_binding_blocks(self):
        self.entry['binding']='';self.save()
        with self.assertRaisesRegex(ValueError,'binding decision'):validate(self.s)
    def test_dynamic_text_cannot_use_an_unlinked_sample_binding(self):
        self.entry['contentKind']='dynamic';self.entry['binding']='sample field';self.save()
        with self.assertRaisesRegex(ValueError,'QA API field binding'):validate(self.s)
