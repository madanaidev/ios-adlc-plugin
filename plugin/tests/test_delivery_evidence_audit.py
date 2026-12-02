import hashlib,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from audit_delivery_evidence import audit


class EvidenceAuditTests(unittest.TestCase):
    def test_copied_image_missing_native_cases_and_inflated_receipt_are_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def write(name,data):(root/name).write_text(json.dumps(data))
            for kind,source in [('unit-tests','func testUnit() { XCTAssertEqual(sut.value, 1) }'),('ui-tests','let app=XCUIApplication(); func testUI() { app.launch(); app.buttons["Go"].tap(); XCTAssertTrue(app.staticTexts["Next"].exists) }')]:
                p=root/(kind+'.swift');p.write_text(source)
                write(kind+'.json',{'entries':[{'path':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'testIds':['Tests/testUnit' if kind=='unit-tests' else 'UITests/testUI']}]})
            (root/'reference.png').write_bytes(b'copied-reference');(root/'actual.png').write_bytes(b'copied-reference')
            write('visual-report.json',{'entries':[{'screenId':'S','reference':{'path':'reference.png'},'actual':{'path':'actual.png'},'status':'passed'}]})
            write('xcode-receipt.json',{'testsPassed':326,'summary':{}})
            before={p.name:p.read_bytes() for p in root.iterdir()}
            with patch('native_receipt.observe',return_value=({'passedTests':1},{'Tests/testUnit':'Passed'})):
                report=audit(root,root,root/'fixture.xcresult')
            self.assertEqual(report['status'],'blocked');self.assertEqual(report['native']['actualUIIds'],0)
            self.assertTrue(report['visual'][0]['sameReferenceBytes']);self.assertFalse(report['productionReady'])
            self.assertEqual(before,{p.name:p.read_bytes() for p in root.iterdir()})
    def test_missing_inputs_are_findings_not_silent_success(self):
        with tempfile.TemporaryDirectory() as d:
            report=audit(d,d);self.assertEqual(report['status'],'blocked');self.assertEqual(report['native']['status'],'not-run')
