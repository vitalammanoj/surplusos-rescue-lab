# SurplusOS architecture (MVP)

```mermaid
flowchart TD
    A[Donor text / optional photo] --> B[AI extraction adapter]
    B --> C[Draft structured lot]
    C --> D[Donor confirms fields]
    D --> E[Coordinator reviews evidence]
    E --> F[Versioned deterministic policy pack]
    F -->|Eligible only| G[CP-SAT allocation engine]
    F -->|Needs information / Blocked| H[Decision receipt + reason]
    G --> I[Simple vehicle and time feasibility]
    I --> J[Allocation explanation]
    J --> K[Dispatch task lifecycle]
    H --> L[Append-only event log]
    K --> L
    L --> M[Schedule-II-aligned draft export]
    G --> N[Nearest-feasible baseline comparison]
```

## Trust boundary

- The AI adapter returns a draft; it has no permission to set `donor_confirmed`, `coordinator_reviewed`, or a policy verdict.
- Human confirmation and review are explicit fields.
- Policy evaluation is deterministic and versioned.
- The optimizer receives only currently eligible lots.
- The MVP uses Haversine distance divided by a configurable average speed if a road-routing service is unavailable. It is not a road ETA.
- Ledger hashing is tamper-evident, not immutable or tamper-proof.

## MVP routing constraint

One pickup and one delivery per vehicle per planning batch. Multi-stop VRP is deliberately excluded.
```
