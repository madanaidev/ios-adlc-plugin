import XCTest

final class HomeTests: XCTestCase {
    @MainActor
    func testActionAndReset() {
        let app = XCUIApplication()
        app.launch()
        let count = app.staticTexts["home.count"]
        XCTAssertTrue(count.waitForExistence(timeout: 5))
        XCTAssertEqual(count.value as? String, "0")
        app.buttons["home.increment"].tap()
        XCTAssertEqual(count.value as? String, "1")
        app.buttons["home.reset"].tap()
        XCTAssertEqual(count.value as? String, "0")
    }
}
