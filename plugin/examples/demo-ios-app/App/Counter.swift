struct Counter {
    static let limit = 10
    private(set) var value = 0

    mutating func increment() {
        guard value < Self.limit else { return }
        value += 1
    }

    mutating func reset() { value = 0 }
}
