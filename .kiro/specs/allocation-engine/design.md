# Allocation engine – design

Generate feasible lot-recipient-vehicle candidate rows after the safety gate. Enforce recipient registration/facility review, category/dietary compatibility, handling-profile compatibility, quantity, recipient demand/storage capacity, vehicle capacity, time windows and safety buffer. Use OR-Tools CP-SAT when available; deterministic greedy fallback is explicitly labelled. Each vehicle can perform only one pickup/drop-off trip in a planning batch. Travel time fallback is a Haversine approximation, not a road-network ETA.
