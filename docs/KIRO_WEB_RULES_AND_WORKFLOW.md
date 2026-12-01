# Kiroween 2026 — Kiro Web rules and team workflow

**Prepared:** 1 December 2026  
**Project:** SurplusOS  
**Category:** Frankenstein  
**Purpose:** A practical checklist for using Kiro Web accurately and preserving evidence of real Kiro-assisted development.

> This document summarizes the official Kiroween rules and the official Kiro documentation checked on 1 December 2026. The hackathon rules control if a product-documentation detail conflicts with them.

## 1. Competition requirements that affect our build

The official rules require all of the following:

- Build a working software application **using Kiro**. The allowed Kiro surfaces are IDE, CLI, Web and/or Kiro Crew. The rules warn that insufficient Kiro use can lead to disqualification.
- The application must install and run consistently on its intended platform and behave as shown in the demo video and described in the submission.
- The project must be newly created during the submission period, which began on 30 October 2026. Frameworks, libraries and starter templates are permitted. Any other pre-existing code or work incorporated into the project must be disclosed.
- Publish the source on **GitHub** (not GitLab or Bitbucket). The repository must be public, open-source under a visible licence, and include all source, assets and run instructions.
- Keep the `/.kiro` directory at the repository root. Do not add `.kiro` or any of its subfolders to `.gitignore`.
- Provide a functional application URL, a project description, and a public YouTube demo video shorter than three minutes. The video must show the project operating on its intended device/platform. Avoid third-party trademarks and copyrighted music/material unless permission is available.
- Explain how Kiro was actually used. The rules explicitly invite detail about Kiro surfaces, custom agents, hooks, spec-driven development, steering, MCP, property-based testing and Powers. These are examples of areas to explain; the rules do not say every one must be used.
- Make the working project available free of charge for judges' testing through the judging period. Add credentials and testing instructions in the submission form if the project requires login.

**Submission deadline:** 4 December 2026, 2:00 PM Pacific Time = **5 December 2026, 3:30 AM India Standard Time**.

**Credit reminder from the credit notice:** redeem any issued credit code by Friday, 4 December 2026. A submitted credit request is not proof that credits have been approved or delivered.

## 2. What Kiro Web can do for this project

Kiro Web is the browser-based agent at `https://app.kiro.dev/`. The official documentation describes three work modes:

1. **Collaborative/default mode:** discuss an approach, edit code with the agent, iterate and ask it to open a pull request.
2. **Spec mode:** define requirements, a technical design and an implementation task list before code execution.
3. **Autonomous mode:** delegate an outcome for planning and implementation, then review the resulting pull request.

Kiro Web works with connected GitHub repositories. Start a session, select the SurplusOS repository and the intended branch, then describe one bounded task. Kiro clones the selected repository into its cloud sandbox. Review the resulting file changes and pull request before merging; Kiro documentation says changes are reviewed before they reach the default branch and are not merged automatically.

Kiro Web now has a terminal in the session workspace. Use it to run the backend tests, frontend build and other verification commands; the Web changelog announced this on 16 November 2026.

Official pages:

- Kiro Web: https://kiro.dev/docs/web/
- Working with the Web agent: https://kiro.dev/docs/web/using-the-agent/
- Creating Web tasks: https://kiro.dev/docs/web/using-the-agent/creating-tasks/
- Specs: https://kiro.dev/docs/specs/
- Steering: https://kiro.dev/docs/steering/
- Hooks: https://kiro.dev/docs/hooks/
- Hook trigger availability: https://kiro.dev/docs/hooks/types/
- Web changelog (terminal and other Web updates): https://kiro.dev/changelog/web/

## 3. Kiro Web prerequisites and safety

- The current Kiro Web documentation lists **Pro, Pro+, Pro Max or Power** as the plans on which Kiro Web is available. A one-time hackathon credit request should not be assumed to change the account's plan entitlement. Verify that `app.kiro.dev` allows the team account to create a session.
- The official hackathon rules warn that feature, model and functionality availability can vary by region. Use only a model/feature the account can actually access from its region; do not design the submission around an unavailable model.
- Connect only the SurplusOS repository that the team controls. Kiro's setup guidance warns that the agent follows instructions found in repository content, including potentially malicious instructions. Review unfamiliar files before connecting the repo.
- Never commit `.env`, API keys, AWS credentials, personal information or real donor/recipient data. Keep secrets server-side and use placeholder values in `.env.example`.
- Use a dedicated feature branch for Kiro work. Do not give the agent permission to push directly to the default branch or merge unreviewed work.
- Give Kiro bounded tasks with context and acceptance criteria. Do not ask it to rewrite the whole application in one prompt.

## 4. Kiro capabilities: what to use and what not to claim

| Capability | Kiro Web status / use for SurplusOS | Evidence to keep |
|---|---|---|
| Spec-driven development | Supported. Use Spec mode for the policy gate, allocator, persistence and receipt milestones. | `requirements.md`, `design.md`, `tasks.md`, session timeline and PRs. |
| Steering | Supported. Web reads workspace steering from `.kiro/steering/`. Keep product, architecture and safety invariants there. | Committed steering files and examples of the agent following them. |
| Terminal | Supported in Web since 16 Nov 2026. Run tests/builds in the cloud workspace. | Terminal output and test/build results. |
| Hooks | The current trigger reference lists Web support for Prompt Submit, Agent Stop, Session Start, Pre Tool Use and Post Tool Use. File Create/Save/Delete and Pre/Post Task Execution are listed for IDE/CLI, not Web. Hook documentation has some surface/action tables that are not fully consistent, so verify the exact trigger and action in the live Web UI before depending on a hook. | Committed `.kiro/hooks/*.json`, a real trigger run and its output. If it does not run in Web, do not claim it did; use a supported Kiro surface or run checks manually in Web Terminal. |
| Property-based testing | The Kiro Specs documentation lists the built-in **Correctness** feature for IDE only, not Web. We can still use the Python Hypothesis library in this repository and ask Kiro Web to author/run those tests, but describe it as Hypothesis-based PBT, not as the Kiro IDE Correctness feature. | Test files, dependency, run output and any genuine bug caught. |
| Custom agents, MCP, Powers, Workflows | Optional. Add only if they materially help within the deadline. | Actual config/use and a concrete example; otherwise omit from the Kiro write-up. |

**Important:** Do not claim that Kiro generated or executed a file, spec, hook, test, agent or integration unless the team actually used it that way. The existing `.kiro` contents in this starter are present, but this archive alone does not prove they were created by Kiro.

## 5. Required Kiro Web working procedure

### Before the first session

- Create or identify the team's GitHub repository and make sure it is public for submission. The current starter archive is not itself a Git repository and contains no Git remote.
- Commit the current starter as a clearly dated baseline, after checking that all incorporated work is eligible under the new-project rule. Preserve the original starter separately.
- Check that `.kiro/` is at the root and is not ignored. This starter already has `.kiro/specs/`, `.kiro/steering/` and a `.gitignore` that does not exclude `.kiro`.
- Confirm the repository contains no secrets or private data before connecting it to Kiro Web.

### For each Kiro task

1. Open `app.kiro.dev`, create a new session and select the SurplusOS GitHub repository and feature branch.
2. Use **Spec mode** for a new milestone. Ask Kiro to inspect the existing implementation and existing specs first, then prepare requirements, design and tasks. Review these before asking it to execute.
3. Keep one milestone per task/PR. Include the files in scope, invariants, non-goals and acceptance criteria.
4. Ask Kiro to implement the approved tasks and add regression tests. Require it to state which tests it ran and show exact results.
5. Run the tests/build yourself in the Web Terminal. Review the diff for unintended changes, security issues, unsupported legal claims and regressions.
6. Give feedback through the PR review; merge only after the team approves the implementation and verifies it.
7. Update `docs/KIRO_USAGE.md` with facts and evidence from that actual session. Never fill planned work in as completed work.

### Evidence capture

For the eventual Kiro usage write-up and video, retain:

- Screenshots or session links showing spec planning, implementation and reviews.
- The committed `.kiro/specs/` and `.kiro/steering/` files.
- Any real hook JSON and evidence that the chosen trigger fired.
- Terminal output for backend tests and frontend builds.
- PR links/commit history showing Kiro-assisted changes and human review.
- Any genuine property-test failure that was discovered, fixed and retained as a regression test.

## 6. SurplusOS implementation sequence to hand to Kiro

Keep the product scope frozen. Have Kiro work in this order:

1. **Policy and evidence lifecycle:** make the versioned policy pack the single source of truth; rename `ELIGIBLE` to `READY_FOR_ALLOCATION`; separate pre-allocation evidence from handover and post-distribution records; do not gate pre-allocation on a temperature value that is only collected at handover.
2. **Policy engine and tests:** load policy rules from the pack, preserve source/clause metadata, keep AI output as draft only, and test missing/negative/confirmed/reviewer-approved cases.
3. **Allocator hardening:** make CP-SAT and greedy use the same hard constraints; independently validate every returned plan; report actual solver status; keep fallback clearly labelled and never relax safety gates.
4. **Persistence:** replace process-only in-memory state with SQLite for the MVP so lots, evaluations, receipts and ledger events survive restart. Avoid adding full authentication/RBAC unless required.
5. **Decision Receipt and audit:** preserve source input, extracted draft, confirmations, policy version/hash, rule results, solver snapshot/status, allocation, event history and verification status. Show what the software did not assess. Describe the hash chain as tamper-evident, not tamper-proof.
6. **Intake and UI:** manual intake must always work; optional Gemini extraction may create a draft only. Add donor confirmation and coordinator review before allocation. Complete The Pass review/dispatch/receipt flow.
7. **Demo and proof:** implement repeatable scenarios for missing evidence, successful eligible allocation, vehicle cancellation/re-plan, receipt tampering and Greedy-vs-CP-SAT comparison. Label all demo records as simulated.

Do not add a public marketplace, full multi-stop routing, live GPS, production auth, payments, messaging, demand forecasting or unrelated features during this MVP.

## 7. First Kiro Web session prompt

Paste this into a **new Kiro Web session in Spec mode** after the public GitHub repository is connected:

> This is SurplusOS, our Kiroween 2026 Frankenstein project. Read the root README, `docs/PROJECT_DECISIONS.md`, `docs/ARCHITECTURE.md`, all existing `.kiro/steering/` files and the existing specs before changing anything. First inspect the actual code and run the current backend test suite. Do not edit application code in this first task. Create or revise a Kiro Spec for the first milestone: policy/evidence lifecycle refactor. The required target states are `READY_FOR_ALLOCATION`, `NEEDS_INFORMATION` and `BLOCKED`. The policy pack must become the single source of truth for rule IDs, source type, clause/source reference, applicable food category, evidence requirement, lifecycle stage, outcome and explanation. Separate pre-allocation evidence from handover evidence and distribution records. A handover temperature record must not be demanded during pre-allocation. Gemini or any other AI extraction is draft-only and cannot set a policy status or donor declaration. No universal time/temperature threshold may be invented. The system is decision support, not a food-safety certification. Keep the MVP scope small. Produce requirements, design, tasks and explicit acceptance criteria; identify contradictions between the current code and this target. Do not claim that any rule is legally validated unless an official source and clause are provided. Stop after the spec is ready for human review.

After the team reviews this first spec, ask Kiro to implement only its approved tasks in a separate task/PR.

## Sources checked

- Kiroween official rules: https://kiroween.devpost.com/rules
- Kiro Web documentation: https://kiro.dev/docs/web/
- Kiro Web agent workflow: https://kiro.dev/docs/web/using-the-agent/
- Kiro Web task guidance: https://kiro.dev/docs/web/using-the-agent/creating-tasks/
- Kiro Specs: https://kiro.dev/docs/specs/
- Kiro Steering: https://kiro.dev/docs/steering/
- Kiro Hook trigger support: https://kiro.dev/docs/hooks/types/
- Kiro Web changelog: https://kiro.dev/changelog/web/
