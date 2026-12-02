import SwiftUI

@main
struct DemoApp: App {
    var body: some Scene {
        WindowGroup { HomeView() }
    }
}

struct HomeView: View {
    @State private var counter = Counter()

    var body: some View {
        VStack(spacing: 24) {
            Text("Community actions")
                .font(.title)
                .accessibilityAddTraits(.isHeader)
            Text("\(counter.value)")
                .font(.largeTitle)
                .accessibilityIdentifier("home.count")
                .accessibilityLabel("Action count")
                .accessibilityValue("\(counter.value)")
            Button("Add action") { counter.increment() }
                .accessibilityIdentifier("home.increment")
                .disabled(counter.value == Counter.limit)
            Button("Reset") { counter.reset() }
                .accessibilityIdentifier("home.reset")
        }
        .padding()
    }
}
