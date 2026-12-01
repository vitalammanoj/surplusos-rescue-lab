# Allocation engine – requirements

## Goal
Allocate only currently eligible lots to compatible, verified recipients and available vehicles, subject to quantity, demand, storage, vehicle-capacity and travel-time constraints.

## MVP restrictions
- One pickup and one drop-off per vehicle per planning batch.
- No multi-stop VRP in the first implementation.
- Estimated travel time is a planning approximation, not a promise.
- Infeasible quantities remain unallocated with a reason.

## Acceptance criteria
- Ineligible or held lots never enter the optimization model.
- A lot is never over-allocated.
- A recipient never receives more than demand or storage capacity.
- A vehicle never exceeds capacity and receives at most one trip in an MVP plan.
- The plan respects pickup/availability and recipient opening windows, plus a configurable safety buffer before use-by.
- Every allocation includes a score breakdown and plain-language explanation.
- Solver failure returns a clearly labelled fallback or infeasible status; no hard constraint is relaxed.
