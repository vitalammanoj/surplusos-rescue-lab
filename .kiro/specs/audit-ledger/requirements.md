# Audit and export – requirements

## Goal
Maintain a traceable history of donation and dispatch decisions and produce a Schedule-II-aligned record draft.

## Acceptance criteria
- State transitions append events with actor, timestamp, entity, payload and previous hash.
- Ledger verification detects modified event payloads or broken chain links.
- No API endpoint deletes or edits an existing event.
- Export includes all Schedule II data fields and explicitly lists missing fields for coordinator review.
- Export is labelled as a draft and not an official filing.
- Hash chaining is described as tamper-evident, not immutable or tamper-proof.
