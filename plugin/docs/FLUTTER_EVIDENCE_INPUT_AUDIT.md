# Canonical Flutter evidence input audit

Use this read-only preflight before attempting requirement/execution closure. It does not create requirements, approve history or execute tests.

```bash
python scripts/adlc_runtime.py evidence-input-audit \
  --import-root <STRUCTURED_IMPORT_DIRECTORY> \
  --requirements <REQUIREMENTS_JSON_OR_INTENDED_PATH> \
  --srs-model <SRS_MODEL_JSON_OR_INTENDED_PATH> \
  --packet <FLUTTER_BEHAVIOR_PACKET_JSON_OR_INTENDED_PATH> \
  --out <INPUT_GAP_REPORT_JSON>
```

All paths are explicit. Missing files are reported together, including their intended paths. Prose/Markdown is not silently converted to structured input. The audit checks import hashes, requirement/SRS schemas, nonempty unique requirement IDs and known screen references, exact SRS screen coverage, known SRS requirement IDs, unresolved assumptions/questions, the packet's interaction contract, source/reference identities and explicit effect scopes. With a packet present, SRS unit/UI entries must reference its declared Jira case IDs. It records input file hashes.

Exit 2 always indicates more work: `needs-canonical-evidence-inputs` lists missing/invalid/inconsistent inputs; `needs-executable-evidence-and-independent-review` means these limited input checks completed. Both retain implementation/native/visual/lifecycle/production approval as false. Corrupted imported evidence or unreadable inputs fail with exit 1. An input report is not a full component/semantic traceability check and cannot replace the separate source/host/native requirement audits.

When old requirements/SRS exist, preserve them and their provenance. Check them against current user decisions and the selected runtime. An old platform-specific case ID, destination, consent statement or recorded approval does not establish the current app behavior. Prepare a separately reviewable current packet from actual supplied design and trusted decisions; leave unknowns unresolved. Never invent Jira execution, a reviewer identity or an approval to fill gaps.

Continue with [requirement and native visual evidence](FLUTTER_REQUIREMENT_AND_VISUAL_EVIDENCE.md). Missing inputs must not be waived by a passing test count or an old audit summary.

To create unresolved current-runtime candidates and validate explicit scroll-reference contracts, see [evidence plan preparation](FLUTTER_EVIDENCE_PLAN.md). A generated draft must not be treated as a missing-input waiver or approval.
