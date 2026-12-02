import XCTest
@testable import Demo

final class CounterTests: XCTestCase {
    func testIncrement() {
        var counter = Counter()
        counter.increment()
        XCTAssertEqual(counter.value, 1)
    }

    func testLimit() {
        var counter = Counter()
        for _ in 0..<20 { counter.increment() }
        XCTAssertEqual(counter.value, Counter.limit)
    }

    func testReset() {
        var counter = Counter()
        counter.increment()
        counter.reset()
        XCTAssertEqual(counter.value, 0)
    }
}
