# Candidate testing handoff

The ZIP contains the complete ios-adlc-plugin 0.5.0-rc.8 candidate. Extract into a temporary directory and review DYNAMIC_BEHAVIOR.md and RENDER_FIDELITY.md before replacing an existing installation. Keep project .ios-adlc run history, QA data and the Python environment outside the plugin folder. Existing policy 2 compatibility is retained; policy 3 implementation/review now require behavior-review.json. Do not reset the run or recreate Jira stories.

From the extracted plugin root, run your project interpreter against scripts/validate_plugin.py, scripts/validate_artifacts.py and unittest discover -s tests -p 'test_*.py'. Install through the host's existing plugin installation procedure in README.md. This task did not install the candidate or perform connector writes.

The current app has 47 source findings, including 8 blocking empty actions/sample-data fallbacks. See evaluations/rc8-app-behavior-audit.json. These are evidence for the next native repair run, not changes applied to the app. Static money findings require independent contract review; not every monetary literal is a defect. Complete repair, current XCTest/XCUITest, real QA API and all-screen resource/render evidence before production acceptance.
