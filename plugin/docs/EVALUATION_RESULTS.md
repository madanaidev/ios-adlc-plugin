# Historical draft evaluation results — 0.5.0-rc.2

Reviewed 2026-10-07. Scope: draft screen specifications, Jira-style descriptions and proposed unit/UI cases. Trials ran in isolated Codex subagents using raw exported screenshots/node trees. They did not run Antigravity, real app code, Mac/Xcode or live providers. Model reviewer judgments are not human-calibrated yet; full host transcripts/model build identifiers were unavailable.

Initial instructions: Welcome passed 2/3, Email Login 0/3. Failures centered on vague behavior/test assertions. After specific-oracle guidance, the revised trials and held-out Product Details task produced:

| Screen | First-pass drafts accepted | Accepted after review/repair |
| --- | --- | --- |
| welcome | 2/3 | 3/3 |
| email-login | 3/3 | 3/3 |
| product-details | 1/3 | 3/3 |

Three drafts required one repair round: Welcome grouped child geometry, Product Details omitted copy/components and Product Details duplicate case IDs. Failed artifacts and reviews are retained with first-pass and final reports. A grader defect incorrectly rejected empty appearance for genuinely unstyled frames; source-conditional handling and regression tests fixed the harness without removing meaningful style requirements.

All 122 runtime regressions passed; plugin/schema/example checks passed. The current offline agent-output stage passed. This small sample demonstrates the review/repair pipeline on these tasks; it does not establish universal consistency, measured model improvement or working app pixels. Different trial counts/tasks make aggregate baseline-versus-revised percentages unsuitable as a controlled comparison.

The runtime now requires a current independent document-review report before the user approves the consolidated plan. No additional user checkpoint is added for routine review/repair. Twenty skills and fourteen agents provide procedure coverage; only the exercised draft-analysis pipeline has agent-output evidence here. Other specialist acceptance tasks remain listed in evaluations/task-matrix.json.

The release checker remains blocked by missing live lifecycle evidence. Release readiness requires actual native tests, matching-state app capture and visual review, accessibility, real API/auth/database and authorized Jira/GitHub/CI verification. Keep productionReady false until those pass.

These results remain historical for rc3; instruction bytes are frozen under evaluations/instructions/rc2. Rc3 validation adds deterministic source/resource/render contract regressions and a preserved failing screenshot pair. No successful native-render repair trial was performed.

Rc4 extends whole-project QA plans and runtime gates. Its local regressions and independent validator code review are recorded in LOCAL_VALIDATION.json. No current agent-produced project QA package, seeded backend or native end-to-end trial was evaluated; historical draft trials remain separate.
