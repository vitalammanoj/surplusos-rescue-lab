# Non-negotiable safety and integrity invariants

1. AI output is a draft. It never confirms donor declarations or coordinator review.
2. A lot with missing mandatory information is held for review; it is never silently treated as eligible.
3. A lot explicitly declared unsafe, already served, expired, or with an explicitly failed mandatory handling check is blocked from allocation.
4. The optimizer receives only lots whose current policy evaluation is ELIGIBLE.
5. Never invent universal time/temperature limits. Use a reviewed, versioned handling profile with a source and effective date.
6. Never describe this software as certifying food safety or guaranteeing legal compliance.
7. The optimizer must never relax hard constraints to return a plan.
8. Total allocated quantity cannot exceed lot quantity, recipient demand/storage capacity, or vehicle capacity.
9. Every decision and state transition must carry a traceable actor, timestamp, policy version where applicable, and reason.
10. Demo data is synthetic and labelled SIMULATED in UI, API and documentation.
