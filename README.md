# SurplusOS — THE RESCUE LAB | Kiroween 2026 working starter

**Product:** SurplusOS  
**Experience identity:** THE RESCUE LAB  
**Tagline:** Reassemble the system. Rescue the surplus.

SurplusOS is an evidence-first, policy-aware surplus-food triage and allocation system for redistribution coordinators. THE RESCUE LAB is its Frankenstein-inspired visual identity: a cinematic laboratory entrance leading into a serious operational workspace.

This repository is a **starter baseline, not a complete hackathon submission**. The current code and `.kiro/` drafts pre-date the first Kiro Web implementation session. They must not be described as Kiro-generated. See `docs/PRE_KIRO_BASELINE_AUDIT.md` and `docs/GITHUB_KIRO_HANDOFF.md`.

## Product workflow

1. Intake receives donor-provided text or a photo. AI may draft structured fields, but cannot approve a donation.
2. A human confirms or corrects the evidence.
3. A deterministic, versioned policy pack evaluates the relevant evidence and lifecycle stage.
4. Only lots marked `READY_FOR_ALLOCATION` enter the allocation engine.
5. The optimiser proposes a constrained allocation; an independent validator must check the result.
6. The Surplus Decision Receipt preserves the evidence, policy results, allocation reasoning and audit events.

`READY_FOR_ALLOCATION` means the configured evidence and approval checks are complete. It is **not** a food-safety certification or a guarantee that food is safe.

## Current starter baseline

The existing archive contains:

- FastAPI backend and Pydantic domain models.
- Initial policy evaluation and an optional OR-Tools CP-SAT path with a greedy fallback.
- In-memory audit hash-chain demonstration and Schedule-II-aligned draft record builder.
- Repeatable synthetic demo scenarios.
- Initial React/Vite dispatch dashboard.
- Backend unit tests and draft `.kiro/specs` / `.kiro/steering` files.

The exact baseline audit is in [`docs/PRE_KIRO_BASELINE_AUDIT.md`](docs/PRE_KIRO_BASELINE_AUDIT.md). In the audit environment, backend tests returned **12 passed, 1 skipped** because Hypothesis was not installed. OR-Tools and the frontend production build were not verified in that environment. Do not treat this result as a current CI result.

## Known incomplete work

- Replace the old `ELIGIBLE` status with `READY_FOR_ALLOCATION` throughout the application.
- Move from hard-coded rules to a source-linked, versioned policy pack.
- Separate pre-allocation, handover and post-distribution evidence.
- Add durable persistence; current API data and ledger are in-memory.
- Verify CP-SAT and greedy outputs through one independent validator.
- Preserve real solver status, deterministic settings and explainable unallocated reasons.
- Add the Gemini draft-extraction adapter and human confirmation flow.
- Complete intake → review → dispatch → Decision Receipt.
- Add and verify real Kiro hooks only if used; complete `docs/KIRO_USAGE.md` from actual evidence.

## THE RESCUE LAB design

See [`docs/RESCUE_LAB_DESIGN_BRIEF.md`](docs/RESCUE_LAB_DESIGN_BRIEF.md) for the approved visual direction and page-by-page rules. The landing page can be cinematic and Frankenstein-inspired; the day-to-day workspace must remain legible, accessible and operationally credible.

## Getting started

Backend instructions: [`backend/README.md`](backend/README.md)  
Frontend instructions: [`frontend/README.md`](frontend/README.md)

## Kiro and GitHub handoff

Follow [`docs/GITHUB_KIRO_HANDOFF.md`](docs/GITHUB_KIRO_HANDOFF.md), then use [`docs/KIRO_FIRST_SESSION_PROMPT.md`](docs/KIRO_FIRST_SESSION_PROMPT.md) in Kiro Web Spec mode. The GitHub connection in ChatGPT and Kiro's own GitHub App access are separate authorisations.

## Food-safety and regulatory scope

The policy checklist maps selected items from the official Food Safety and Standards (Recovery and Distribution of Surplus Food) Regulations, 2019. It does not claim complete coverage of all Indian food law or later amendments. Before any real pilot, a qualified food-safety/legal reviewer must validate current applicability and each category-specific handling policy.

Official source: https://fssai.gov.in/upload/uploadfiles/files/Gazette_Notification_Surplus_Food_06_08_2019.pdf  
Official operational guidance for collection from caterers: https://sharefood.eatrightindia.gov.in/guidance-for-fresh-cooked-food.html

Neither AI image extraction nor software policy evaluation certifies food as safe. Physical inspection, hygiene, actual cold-chain conditions and other real-world responsibilities remain outside what this software can independently verify.
