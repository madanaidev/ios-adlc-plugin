import json,sys,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from native_receipt import validate


class NativeReceiptTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.bundle=Path(self.tmp.name)/'tests.xcresult';self.bundle.mkdir()
        self.summary={'passedTests':1,'failedTests':0,'skippedTests':0,'totalTestCount':1}
        self.tree={'children':[{'nodeType':'Test Case','nodeIdentifier':'UnitTests/testOne','result':'Passed'}]}
        self.receipt={'resultBundle':str(self.bundle),'testsPassed':1,'testsFailed':0,'summary':self.summary,'executedTestIds':['UnitTests/testOne']}
    def tearDown(self):self.tmp.cleanup()
    def check(self,expected):
        def response(argv,**kwargs):return SimpleNamespace(returncode=0,stdout=json.dumps(self.summary if argv[4]=='summary' else self.tree))
        with patch('native_receipt.platform.system',return_value='Darwin'),patch('native_receipt.subprocess.run',side_effect=response):return validate(self.receipt,expected)
    def test_real_parsed_counts_and_identifiers_required(self):self.check({'UnitTests/testOne'})
    def test_nourish_inflated_totals_rejected(self):
        self.receipt['testsPassed']=326
        with self.assertRaisesRegex(ValueError,'counts/summary'):self.check({'UnitTests/testOne'})
    def test_unit_only_bundle_cannot_qualify_ui(self):
        with self.assertRaisesRegex(ValueError,'missing or failing'):self.check({'UnitTests/testOne','UITests/testInteraction'})
    def test_skipped_results_block(self):
        self.summary['skippedTests']=1
        with self.assertRaisesRegex(ValueError,'skipped'):self.check({'UnitTests/testOne'})
    def test_invented_test_identifiers_rejected(self):
        self.receipt['executedTestIds'].append('UITests/testNotExecuted')
        with self.assertRaisesRegex(ValueError,'executed tests differ'):self.check({'UnitTests/testOne'})
