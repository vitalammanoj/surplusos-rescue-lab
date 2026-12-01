# Product decisions – 1 December 2026

## Decision
Do not build a public donor/NGO marketplace. Build a coordinator-facing decision and accountability engine for a small institutional surplus-food network.

## Working product name
SurplusOS (provisional; trademark/domain/Devpost/GitHub availability still needs checking).

## Primary user
A coordinator at an existing food recovery organisation or institutional kitchen who already has known donors and recipient organisations.

## Specific job to be done
When a donation is offered, determine what required evidence is present, what needs human review, whether it may proceed under the configured policy checklist, which recipient/vehicle options are feasible, and why the plan was selected. Keep a traceable record for the handoff and distribution.

## Core differentiator
A donation produces a decision receipt linking:
- donor-provided evidence and human confirmations;
- policy pack/version and rule-by-rule outcomes;
- eligible/held/blocked status and reasons;
- candidate recipient/vehicle constraints;
- allocation and alternative/counterfactual explanation;
- lifecycle events and a tamper-evident hash chain;
- a Schedule-II-aligned record draft with missing fields shown.

## Why this is a stronger Frankenstein project
The product joins probabilistic multimodal extraction, human attestation, deterministic rule evaluation, mathematical optimization, and cryptographic audit. The connection is functional: the output of each subsystem becomes the controlled input to the next. The system prevents an LLM from making safety or allocation decisions.

## Explicit non-goals for the hackathon MVP
- Public marketplace onboarding or real NGO recruitment.
- Real-world food collection, transport or serving.
- Food-safety certification or legal-compliance guarantee.
- Demand forecasting or generic machine learning.
- Full multi-stop vehicle routing.
- Live GPS tracking, payments, messaging integrations or IoT hardware.
- Claims of real meals saved or emissions avoided.

## MVP proof points
1. A missing-evidence lot is held and the solver cannot allocate it.
2. A donor-declared unsafe/expired lot is blocked and the solver cannot allocate it.
3. A complete, human-confirmed lot is allocated within quantity, demand, vehicle and time-window constraints.
4. If a vehicle is cancelled, rerunning the plan produces a new feasible plan or an explicit unallocated reason.
5. The decision receipt can be verified and exported as a draft record.
6. The optimizer is compared against a simple nearest-feasible baseline on the same synthetic scenarios; no real-world performance claim is made.

## Visual identity — locked 1 December 2026

- **Experience identity:** THE RESCUE LAB — powered by SurplusOS.
- **Tagline:** Reassemble the system. Rescue the surplus.
- **Direction:** Frankenstein-inspired laboratory atmosphere around a credible coordinator operations tool.
- **Landing page:** cinematic dark laboratory / Kiroween identity.
- **Operational workspace:** restrained, legible dark command centre.
- **Evidence and Decision Receipt:** forensic inspection-file language and structure.
- **Design guardrail:** Halloween is atmosphere, not horror. No gore, novelty pumpkin/skull graphics or visual cues that trivialise food safety.
- **Reference:** `docs/RESCUE_LAB_DESIGN_BRIEF.md` is the approved visual brief for a separate Kiro Spec and frontend implementation.
