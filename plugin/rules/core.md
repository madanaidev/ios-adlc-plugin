# Core rules

- Evidence over inference.
- Failed/blocked phases block dependent work.
- Persist stable IDs and receipts.
- External writes follow explicit user authorization and host policy. Configuration flags do not grant authorization.
- Runtime state is transactional; one active phase writer at a time.
- An uncertain external write is reconciled before any new write.
