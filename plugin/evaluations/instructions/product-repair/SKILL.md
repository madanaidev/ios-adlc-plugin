---
name: review-and-repair
description: Independently grade specialist documents, stories or code against source evidence, repair concrete defects and preserve first-pass failure history before phase acceptance.
---
# Review and repair

Read docs/AGENT_OPERATING_CONTRACT.md and docs/AGENT_EVALUATIONS.md. The parent owns phase state and approval. This procedure is routine quality work inside approved scope, not another user approval checkpoint.

1. Freeze source/instruction/output hashes. Ask a reviewer distinct from the producer to inspect raw evidence and output. Do not leak a preferred answer. Use concrete rubric judgments and identify component/case/source IDs. Missing evidence is not proof of failure, but unsupported success claims fail.
2. Inspect grouped components down to meaningful descendants. Outer frame bounds alone do not specify inner icon/text arrangement, line height, spacing or alignment. Accept useful component grouping only when all child geometry/style/resource details and QA assertions remain traceable. Do not reward word count or a root-only catch-all.
3. Preserve every failed output and review in attempt history. Return specific defects to the specialist for a minimal task-local revision. Do not change product routes, stack, contracts, external scope or evaluation thresholds to pass. Material changes go to the consolidated plan checkpoint.
4. Re-run deterministic checks and independent review on exact revised hashes. For code/UI, run affected real tests and new captures; edited source is not executed evidence. A model reviewer is calibrated evidence, not a substitute for required native execution or product-owner sampling.
5. Repeat up to two repair rounds. If still failing, leave the phase blocked with concrete unresolved defects; continue independent work. Do not drop failures from the trial set or invent reviewer results. Report first-pass success separately from accepted-after-repair outcomes.
6. Parent accepts only validated final output. Draft spec acceptance is separate from implemented screen fidelity and live integration. Store issues/decisions needed for later slices without repeatedly asking for resolved choices.

Before presenting the consolidated plan, write document-review.json using the exact contract in docs/AGENT_EVALUATIONS.md. policy v2 rejects missing, stale, self-authored or defect-bearing review reports. Generate documentHashes through quality_policy.document_hashes, not ad hoc file checksums; JSON formatting normalization must remain consistent.
