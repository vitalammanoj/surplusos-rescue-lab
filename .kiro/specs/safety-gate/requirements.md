# Safety gate – requirements

## Goal
Evaluate the completeness and declared status of donation evidence using a versioned, deterministic policy checklist mapped to the FSSAI Recovery and Distribution of Surplus Food Regulations, 2019.

## User stories
- As a coordinator, I can see whether a lot is eligible, needs information, or is blocked.
- As a donor, I can see exactly which field or declaration must be corrected.
- As an auditor, I can see the policy pack/version and references behind each rule result.

## Acceptance criteria
- Missing evidence produces NEEDS_INFORMATION, not PASS.
- Explicit negative safety/eligibility declarations produce BLOCKED.
- Packaged and prepared food use their separate label-field requirements.
- A lot past its recorded expiry/last-consumption date is blocked.
- No AI response can directly set the policy status to ELIGIBLE.
- Every result includes a rule ID, outcome, human-readable explanation and source reference.

## Scope limitation
This is a decision-support checklist, not legal advice or a safety certification. Numeric time/temperature gates require a separately reviewed handling policy and are not inferred from a photograph.
