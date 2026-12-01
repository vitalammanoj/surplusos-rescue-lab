# Donation intake – requirements

## Goal
Reduce manual typing by converting donor text/photo evidence into a draft donation record.

## Acceptance criteria
- The initial MVP supports manual text entry even if AI is unavailable.
- AI extraction is optional and returns a draft only.
- Donor must review and confirm every extracted field before policy evaluation can become eligible.
- Preserve raw input and parsed output for debugging, subject to privacy controls.
- Clearly mark fields that are missing or low confidence.
- Never infer food safety, temperature history, expiry dates or donor declarations from an image alone.
