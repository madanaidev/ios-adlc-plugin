# Mac validation demo

This offline authored fixture has no live Figma provenance. It tests the plugin's Mac build/test evidence path, not production design fidelity.

On a Mac with Xcode 16+ and XcodeGen installed:
```bash
xcodegen generate --spec project.yml
xcodebuild -project Demo.xcodeproj -scheme Demo -showdestinations
```
From the plugin root, generate source/test manifests into an empty run folder, then choose an installed simulator destination:
```bash
python3 scripts/demo_manifests.py --out /tmp/adlc-mac-demo
python3 scripts/xcode_runner.py --run /tmp/adlc-mac-demo --repository examples/demo-ios-app --project examples/demo-ios-app/Demo.xcodeproj --scheme Demo --destination 'platform=iOS Simulator,id=<installed-UDID>'
```
The runner rejects missing, skipped or failing expected test IDs. It requires macOS and preserves logs/xcresult. This app and pipeline were authored in Linux; a real Mac run remains required.
