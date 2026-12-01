# Audit and export – design

Every state transition appends an event with actor, timestamp, entity ID, payload, previous hash and event hash. Canonical JSON serialization ensures deterministic hashing. The demo uses in-memory storage; production requires append-only database permissions, transactions, backups and security review. Hash chaining is tamper-evident, not tamper-proof.
