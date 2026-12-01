# Optional Claude/Gemini red-team review prompt

Review the attached SurplusOS starter repository as a skeptical senior engineer and hackathon judge. Do not redesign the idea from scratch or add features without a concrete reason.

Context: Kiroween 2026, Frankenstein track, 3 intermediate developers. We have pivoted from a generic food donation marketplace to a coordinator-facing surplus-food decision engine. Core pipeline: AI/manual intake draft -> donor confirmation -> coordinator review -> versioned deterministic FSSAI-2019-mapped evidence checks -> CP-SAT/greedy allocation -> one-trip-per-vehicle feasibility -> decision receipt and tamper-evident event history.

Please review the actual source code, not just this description. Prioritise:
1. Safety and regulatory misstatements, especially any rule that is incorrectly represented as a legal threshold.
2. Logic bugs in eligibility evaluation and allocation.
3. Missing hard constraints, incorrect fairness objective or misleading solver labels.
4. API/schema mismatches and security risks.
5. Tests that do not cover important invariants.
6. The smallest changes that most improve reliability and judging differentiation before the deadline.

For each finding, provide file path, exact function/line if possible, severity (critical/high/medium/low), why it matters, and a concrete patch. Separate verified regulation facts from engineering recommendations. Do not claim this software certifies food safety. Do not invent features or external partnerships. Finish with a go/no-go recommendation for continuing the MVP.
