# SurplusOS — pre-Kiro baseline audit

**Audit date:** 1 December 2026  
**Scope:** Existing `surplusos_starter.zip` only. No application code was changed during this audit.

## 1. Current project contents

The starter contains a FastAPI backend, a React/Vite frontend, five backend test files, project/architecture notes, an MIT `LICENSE`, and a root `.kiro/` directory.

The `.kiro/` directory currently contains:

- Four spec folders: `allocation-engine`, `audit-ledger`, `donation-intake`, `safety-gate`.
- Three steering files: `architecture.md`, `product.md`, `safety-invariants.md`.
- `hooks/README.md`, but no active hook JSON configuration.

The root `.gitignore` does **not** ignore `.kiro`, which is correct for the Kiroween submission requirement.

The archive does not contain a `.git/` directory or a configured Git remote. It is not yet evidence of a public GitHub repository or of Kiro-generated commits.

## 2. Baseline verification

Command:

```bash
cd backend
python -m pytest -q -rs
```

Result in the audit environment:

```text
12 passed, 1 skipped
SKIPPED tests/test_properties.py:3: could not import 'hypothesis': No module named 'hypothesis'
```

Environment checks:

- FastAPI, Pydantic and HTTPX are installed in the audit environment.
- `hypothesis` is not installed, so the property-test module is skipped.
- `ortools` is not installed, so the CP-SAT branch has not been exercised in this environment; the current runtime uses the greedy fallback.
- Frontend `node_modules` is absent. A Vite/TypeScript production build has not been verified from this archive.

`backend/requirements.txt` already declares both `hypothesis` and `ortools`; they still need to be installed and tested in the team/Kiro environment.

## 3. Gaps to send to Kiro (not marked as complete)

1. `PolicyStatus.ELIGIBLE` remains in the backend and frontend. The agreed product wording is `READY_FOR_ALLOCATION` and must explicitly avoid implying food-safety certification.
2. `temperature_c_at_handover` is currently part of `evaluate_lot()`. Handover evidence belongs at handover, not in the pre-allocation gate. The evidence lifecycle is not yet separated cleanly in the Pydantic model.
3. Policy rules are hard-coded in `backend/app/policy.py`; there is no versioned YAML/JSON policy pack acting as a single source of truth.
4. The current API state and ledger are in-memory (`LOTS` and `InMemoryLedger`) and are lost when the process restarts.
5. CP-SAT and greedy outputs do not yet pass through a shared independent plan validator. The CP-SAT result is labelled `OPTIMAL_OR_FEASIBLE_FOR_MODEL` rather than preserving its actual solver status.
6. The current optimizer uses a weighted score rather than the planned lexicographic priorities. Fairness is a crude penalty based on recent received quantity.
7. Vehicle cancellation/re-planning and the richer unallocated reason codes are not implemented.
8. The Decision Receipt is currently a draft assembled from current lot data, current evaluation and related in-memory events. It does not yet preserve a complete immutable input/policy/solver snapshot; do not describe it as a fully reproducible audit record yet.
9. Gemini extraction, source-input retention, extraction confidence and a donor confirmation interface are not implemented.
10. The frontend is an initial dispatch dashboard; it does not yet provide the complete intake → evidence review → dispatch → receipt flow.
11. There is no configured Kiro hook JSON and no actual Kiro usage evidence recorded. `docs/KIRO_USAGE.md` correctly leaves all actual results as `TODO`.

## 4. Items already present (verify before relying on them)

- Pydantic models for donation lots, recipients, vehicles, policy results, plans and ledger events.
- A pure-Python policy evaluation function with three broad outcomes.
- Packaged/prepared-food-specific fields in the evaluation function.
- A deterministic greedy fallback and an optional OR-Tools CP-SAT path.
- A nearest-first baseline comparison.
- Haversine travel-time estimates clearly described as approximations, not road ETAs.
- An in-memory SHA-256 hash-chain demonstration and a verification endpoint.
- A Schedule-II-aligned draft record builder.
- Repeatable simulated scenarios and a frontend dashboard connected to demo endpoints.

These are starter implementations, not proof that the intended final requirements are satisfied.

## 5. Competition-compliance status based on this archive

| Requirement | Current status from archive |
|---|---|
| Root `.kiro/` directory exists | Present |
| `.kiro/` not excluded by `.gitignore` | Pass |
| Open-source licence file | `LICENSE` present (MIT) |
| Public GitHub repository | Not established by this archive |
| Working deployed application URL | Not established |
| Public YouTube demo under 3 minutes | Not created/verified |
| Actual Kiro-assisted development | Not established; usage log remains TODO |
| Accurate Kiro usage write-up | Not complete; must be filled only after real use |
| Project provenance / new-project rule | Needs team confirmation and disclosure of any pre-existing code/work |

## 6. Provenance note — do not skip

The official rules require the project to be newly created after the submission period began on 30 October 2026. They allow standard resources and starter templates, but require any other pre-existing code/work to be disclosed. This ZIP has no Git history that proves its full authoring timeline. Before submission, the team must confirm when each incorporated component was created and disclose anything that qualifies as pre-existing work. Do not invent commit dates or describe this starter as Kiro-generated unless the team can substantiate that.

## 7. What has been completed before Kiro

- Reviewed the official Kiroween submission requirements and current Kiro Web documentation.
- Inspected the starter archive and recorded the baseline test result.
- Identified what the current code already has and what still needs implementation.
- Prepared `docs/KIRO_WEB_RULES_AND_WORKFLOW.md` and `docs/KIRO_FIRST_SESSION_PROMPT.md` for the team's first genuine Kiro Web session.

No backend or frontend application code has been edited as part of this pre-Kiro audit.

## 8. Additional pre-Kiro preparation

After the initial audit, the team selected **THE RESCUE LAB** as the visual identity for SurplusOS. The following planning documents were added without changing application code:

- `docs/RESCUE_LAB_DESIGN_BRIEF.md` — approved visual direction, design tokens, screen-by-screen treatment and safety/accessibility guardrails.
- `docs/GITHUB_KIRO_HANDOFF.md` — verified GitHub connection state and repository-to-Kiro setup steps.
- `docs/KIRO_FIRST_SESSION_PROMPT.md` — first Spec-mode prompt updated to include the visual identity and provenance instructions.
- `README.md` and `docs/PROJECT_DECISIONS.md` — updated to describe the actual starter baseline and the approved brand direction.

The ChatGPT GitHub connector authenticated the account `vitalammanoj`, but returned zero accessible repositories and zero installed GitHub App installations. The connector does not expose a create-repository action. Therefore a public GitHub repository still needs to be created by the account owner and then authorised separately in Kiro Web.
