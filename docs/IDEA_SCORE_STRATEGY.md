# How the pivot addresses the 6.4/10 idea rating

The 6.4/10 rating is treated as an external baseline, not an official judge score. No future score is guaranteed.

| Likely weakness behind a middling idea rating | Product change | Evidence the demo must show |
|---|---|---|
| Generic food donation marketplace | Coordinator-facing dispatch and evidence engine, not public listings | One coordinator flow from evidence intake to dispatch |
| AI matching is not novel | AI only drafts facts; human confirmation; deterministic policy gate; constrained optimizer | Show a missing/unsafe lot excluded before optimization |
| Too many unrelated features | One pipeline with explicit contracts between five components | Architecture and data flow; each output becomes the next input |
| Social impact too broad | Start with institutional kitchens and existing recovery coordinators | Specific user story and a credible campus/controlled pilot plan |
| Safety claims can be dangerous | Separate evidence completeness, human review and policy checks | Show exact reasons and disclaimers; no AI safety certification claim |
| Optimizer can look like a black box | Explanations, score breakdown, baseline comparison, unallocated reasons | Show why one assignment was selected and why another was rejected |
| Kiro usage may look superficial | Specs, steering invariants, hooks, property-based tests and honest usage log | Show a spec -> code -> test -> caught issue workflow |
| Fake impact metrics undermine trust | Synthetic labels and measurable simulation metrics | Clearly distinguish simulated quantities from real outcomes |

## Internal target for the team's next review

Re-rate the concept only after the following proof points exist:

1. The safety gate has at least three repeatable cases (eligible, needs information, blocked).
2. The optimizer demonstrates capacity and time-window invariants.
3. A transparent baseline comparison is available on identical synthetic inputs.
4. A donation decision receipt can be inspected and verified.
5. At least one person outside the team can complete the demo flow without guidance.

A stronger idea narrative alone does not prove a stronger product. The score should be revisited after the implementation and judge-facing story are tested.
