import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from test_source_quality import inspect

class TestSourceQualityTests(unittest.TestCase):
    def test_nourish_renamed_happy_paths_are_rejected(self):
        source='func testPageCount() { let vm = Pager(initialStep: 2); vm.nextTapped(); XCTAssertTrue(vm.isCompleted) }\nfunc testDataChange() { /* Different scenario name */ let vm = Pager(initialStep: 2); vm.nextTapped(); XCTAssertTrue(vm.isCompleted) }'
        report=inspect(source,'unit-tests');self.assertEqual(report['status'],'blocked');self.assertTrue(any('duplicate executable test body' in e for e in report['errors']))
    def test_actual_different_inputs_are_not_normalized_away(self):
        source='func testFirst() { XCTAssertEqual(vm.page, 1) }\nfunc testSecond() { XCTAssertEqual(vm.page, 2) }'
        self.assertEqual(inspect(source,'unit-tests')['status'],'static-source-check-passed')
    def check(self,body):return inspect('class Cases: XCTestCase { func testCase() { '+body+' } }','unit-tests')['status']
    def test_constant_true_blocked(self):self.assertEqual(self.check('XCTAssertTrue(true, "Verified")'),'blocked')
    def test_constant_false_blocked(self):self.assertEqual(self.check('XCTAssertFalse(false)'),'blocked')
    def test_local_constant_blocked(self):self.assertEqual(self.check('let passed = true; XCTAssertTrue(passed)'),'blocked')
    def test_constant_comparison_blocked(self):self.assertEqual(self.check('XCTAssertEqual(1, 1)'),'blocked')
    def test_self_comparison_blocked(self):self.assertEqual(self.check('XCTAssertEqual(sut.value, sut.value)'),'blocked')
    def test_missing_assertion_blocked(self):self.assertEqual(self.check('sut.login()'),'blocked')
    def test_comment_assertion_is_not_code(self):self.assertEqual(self.check('// XCTAssertTrue(sut.loggedIn)\n'),'blocked')
    def test_real_subject_result_is_allowed(self):self.assertEqual(self.check('sut.login(); XCTAssertEqual(sut.route, .home)'),'static-source-check-passed')
    def test_missing_manifest_method_blocked(self):self.assertEqual(inspect('func testOne() { XCTAssertEqual(sut.value, 3) }','unit-tests',['Cases/testTwo'])['status'],'blocked')
    def test_ui_requires_launch(self):self.assertEqual(inspect('func testOne() { XCTAssertTrue(app.buttons["Login"].exists) }','ui-tests')['status'],'blocked')
    def test_ui_app_queries_and_launch_allowed(self):self.assertEqual(inspect('let app = XCUIApplication(); func testOne() { app.launch(); app.buttons["Login"].tap(); XCTAssertTrue(app.staticTexts["Home"].exists) }','ui-tests')['status'],'static-source-check-passed')
    def test_skip_rejected(self):self.assertEqual(self.check('try XCTSkip("not available"); XCTAssertEqual(sut.value, 3)'),'blocked')
    def test_braces_in_strings_do_not_hide_placeholder(self):self.assertEqual(self.check('let text = "}"; XCTAssertTrue(true)'),'blocked')
    def test_multiline_comment_not_assertion(self):self.assertEqual(self.check('/* XCTAssertEqual(sut.value, 3) */'),'blocked')

    def test_generic_constant_assertion_blocked(self):self.assertEqual(self.check('XCTAssert(true)'),'blocked')
    def test_constant_nil_blocked(self):self.assertEqual(self.check('XCTAssertNil(nil)'),'blocked')
    def test_assertion_in_string_is_not_code(self):self.assertEqual(self.check('let text = "XCTAssertTrue(sut.loggedIn)"'),'blocked')
