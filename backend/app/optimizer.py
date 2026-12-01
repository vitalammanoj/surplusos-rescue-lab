from __future__ import annotations

from datetime import datetime, timedelta
import math
from typing import Any

from .models import (
    Allocation, DonationLot, PlanRequest, PlanResponse, PolicyStatus,
    Recipient, UnallocatedLot, Vehicle,
)
from .policy import evaluate_lot


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_km = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * radius_km * math.asin(math.sqrt(a))


def _lot_deadline(lot: DonationLot) -> datetime | None:
    return lot.use_by_at


def _pair_compatibility(lot: DonationLot, recipient: Recipient, vehicle: Vehicle) -> tuple[bool, str]:
    if not recipient.registration_verified:
        return False, "Recipient registration/licensing evidence has not been verified by an administrator."
    if not recipient.facilities_verified:
        return False, "Recipient transport/storage/reheating facilities have not been reviewed."
    if recipient.accepts_categories and lot.category not in recipient.accepts_categories:
        return False, "Recipient does not accept this food category."
    if recipient.vegetarian_only and lot.vegetarian is False:
        return False, "Recipient accepts vegetarian food only."
    profile = lot.handling_profile.value if hasattr(lot.handling_profile, "value") else lot.handling_profile
    if profile and profile not in recipient.supported_handling_profiles:
        return False, "Recipient has not confirmed capability for this handling profile."
    if profile and profile not in vehicle.supported_handling_profiles:
        return False, "Vehicle has not confirmed capability for this handling profile."
    return True, "Compatible under the supplied demo profile."


def _candidate_minutes(lot: DonationLot, recipient: Recipient, vehicle: Vehicle, request: PlanRequest) -> tuple[int, datetime] | None:
    if lot.donor_lat is None or lot.donor_lon is None:
        return None
    km_to_donor = haversine_km(vehicle.lat, vehicle.lon, lot.donor_lat, lot.donor_lon)
    km_to_recipient = haversine_km(lot.donor_lat, lot.donor_lon, recipient.lat, recipient.lon)
    minutes = math.ceil((km_to_donor + km_to_recipient) / request.average_speed_kmph * 60)
    departure = max(request.now, vehicle.available_from)
    arrival = departure + timedelta(minutes=minutes)
    if arrival < recipient.open_from:
        arrival = recipient.open_from  # waiting is allowed if the time window remains feasible
    deadline = _lot_deadline(lot)
    if departure > vehicle.available_until or request.now > vehicle.available_until:
        return None
    if arrival > vehicle.available_until:
        return None
    if arrival < recipient.open_from or arrival > recipient.open_until:
        return None
    if deadline is None or arrival + timedelta(minutes=request.safety_buffer_minutes) > deadline:
        return None
    return minutes, arrival


def _priority_weight(lot: DonationLot, recipient: Recipient, minutes: int) -> int:
    urgency = int(getattr(lot, "urgency", 2))
    fairness_penalty = min(recipient.recent_received_quantity, 100)
    return max(1, 1000 + urgency * 100 - minutes * 2 - fairness_penalty * 2)


def _eligible_inputs(request: PlanRequest):
    evaluations = [evaluate_lot(lot, request.now) for lot in request.donations]
    evaluation_by_id = {evaluation.lot_id: evaluation for evaluation in evaluations}
    eligible_lots = [lot for lot in request.donations if evaluation_by_id[lot.id].status == PolicyStatus.ELIGIBLE]
    held = [evaluation for evaluation in evaluations if evaluation.status != PolicyStatus.ELIGIBLE]
    return eligible_lots, held


def _candidate_rows(request: PlanRequest, eligible_lots: list[DonationLot]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for lot in eligible_lots:
        for recipient in request.recipients:
            for vehicle in request.vehicles:
                compatible, reason = _pair_compatibility(lot, recipient, vehicle)
                if not compatible:
                    continue
                trip = _candidate_minutes(lot, recipient, vehicle, request)
                if trip is None:
                    continue
                minutes, arrival = trip
                rows.append({
                    "lot": lot, "recipient": recipient, "vehicle": vehicle,
                    "minutes": minutes, "arrival": arrival,
                    "weight": _priority_weight(lot, recipient, minutes),
                })
    return rows


def _greedy_allocate(request: PlanRequest, eligible_lots: list[DonationLot], rows: list[dict[str, Any]]):
    remaining_lot = {lot.id: lot.quantity for lot in eligible_lots}
    remaining_demand = {r.id: min(r.demand_remaining, r.storage_capacity) for r in request.recipients}
    remaining_vehicle = {v.id: v.capacity for v in request.vehicles}
    vehicle_used: set[str] = set()  # MVP restriction: one pickup/drop-off trip per vehicle per plan.
    allocations: list[Allocation] = []

    rows.sort(key=lambda row: (-row["weight"], row["minutes"], row["recipient"].recent_received_quantity))
    for row in rows:
        lot, recipient, vehicle = row["lot"], row["recipient"], row["vehicle"]
        if vehicle.id in vehicle_used:
            continue
        qty = min(remaining_lot[lot.id], remaining_demand[recipient.id], remaining_vehicle[vehicle.id])
        if qty <= 0:
            continue
        remaining_lot[lot.id] -= qty
        remaining_demand[recipient.id] -= qty
        remaining_vehicle[vehicle.id] -= qty
        vehicle_used.add(vehicle.id)
        allocations.append(Allocation(
            lot_id=lot.id, recipient_id=recipient.id, recipient_name=recipient.name,
            vehicle_id=vehicle.id, vehicle_name=vehicle.name, quantity=qty,
            estimated_minutes=row["minutes"], estimated_arrival=row["arrival"],
            score_breakdown={
                "base_weight": 1000,
                "urgency_weight": int(getattr(lot, "urgency", 2)) * 100,
                "travel_penalty": row["minutes"] * 2,
                "fairness_penalty": min(recipient.recent_received_quantity, 100) * 2,
                "total_weight": row["weight"],
            },
            explanation=(f"Assigned {qty} {lot.unit} to {recipient.name}: compatible category, verified recipient, "
                         f"available vehicle, estimated {row['minutes']} minute trip, and within the recorded use-by window."),
        ))

    return allocations, remaining_lot


def _cp_sat_allocate(request: PlanRequest, eligible_lots: list[DonationLot], rows: list[dict[str, Any]]):
    """Optional CP-SAT implementation. Falls back cleanly when OR-Tools is absent."""
    from ortools.sat.python import cp_model  # type: ignore

    model = cp_model.CpModel()
    x: dict[int, Any] = {}
    y: dict[int, Any] = {}
    lots = {lot.id: lot for lot in eligible_lots}
    recipients = {r.id: r for r in request.recipients}
    vehicles = {v.id: v for v in request.vehicles}

    for index, row in enumerate(rows):
        upper = min(row["lot"].quantity, row["recipient"].demand_remaining,
                    row["recipient"].storage_capacity, row["vehicle"].capacity)
        x[index] = model.NewIntVar(0, upper, f"qty_{index}")
        y[index] = model.NewBoolVar(f"used_{index}")
        model.Add(x[index] <= upper * y[index])
        model.Add(x[index] >= y[index])

    for lot_id, lot in lots.items():
        model.Add(sum(x[i] for i, row in enumerate(rows) if row["lot"].id == lot_id) <= lot.quantity)
    for recipient_id, recipient in recipients.items():
        model.Add(sum(x[i] for i, row in enumerate(rows) if row["recipient"].id == recipient_id)
                  <= min(recipient.demand_remaining, recipient.storage_capacity))
    for vehicle_id, vehicle in vehicles.items():
        indexes = [i for i, row in enumerate(rows) if row["vehicle"].id == vehicle_id]
        model.Add(sum(x[i] for i in indexes) <= vehicle.capacity)
        model.Add(sum(y[i] for i in indexes) <= 1)  # one trip per vehicle in the MVP

    # The base allocation reward dominates travel/fairness penalties, so the
    # solver first favours allocating feasible quantity, then better pairings.
    objective = []
    for i, row in enumerate(rows):
        weight = row["weight"]
        objective.append(x[i] * weight - y[i] * 100)
    model.Maximize(sum(objective))

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = request.max_solver_seconds
    status = solver.Solve(model)
    status_name = solver.StatusName(status)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise RuntimeError(f"CP-SAT did not return a feasible plan: {status_name}")

    allocations: list[Allocation] = []
    remaining_lot = {lot.id: lot.quantity for lot in eligible_lots}
    for i, row in enumerate(rows):
        qty = solver.Value(x[i])
        if qty <= 0:
            continue
        lot, recipient, vehicle = row["lot"], row["recipient"], row["vehicle"]
        remaining_lot[lot.id] -= qty
        allocations.append(Allocation(
            lot_id=lot.id, recipient_id=recipient.id, recipient_name=recipient.name,
            vehicle_id=vehicle.id, vehicle_name=vehicle.name, quantity=qty,
            estimated_minutes=row["minutes"], estimated_arrival=row["arrival"],
            score_breakdown={"total_weight": row["weight"], "solver_status": status_name},
            explanation=(f"CP-SAT assigned {qty} {lot.unit} to {recipient.name} under quantity, demand, "
                         f"vehicle-capacity, compatibility and time-window constraints."),
        ))
    return allocations, remaining_lot, status_name


def _nearest_first_baseline(request: PlanRequest, eligible_lots: list[DonationLot], rows: list[dict[str, Any]]) -> int:
    """Simple nearest-feasible baseline for comparison; not a production benchmark."""
    rem_lot = {lot.id: lot.quantity for lot in eligible_lots}
    rem_rec = {r.id: min(r.demand_remaining, r.storage_capacity) for r in request.recipients}
    rem_vehicle = {v.id: v.capacity for v in request.vehicles}
    used: set[str] = set()
    total = 0
    for row in sorted(rows, key=lambda r: r["minutes"]):
        lot, rec, veh = row["lot"], row["recipient"], row["vehicle"]
        if veh.id in used:
            continue
        qty = min(rem_lot[lot.id], rem_rec[rec.id], rem_vehicle[veh.id])
        if qty > 0:
            total += qty
            rem_lot[lot.id] -= qty
            rem_rec[rec.id] -= qty
            rem_vehicle[veh.id] -= qty
            used.add(veh.id)
    return total


def create_plan(request: PlanRequest) -> PlanResponse:
    eligible_lots, held = _eligible_inputs(request)
    rows = _candidate_rows(request, eligible_lots)
    baseline = _nearest_first_baseline(request, eligible_lots, rows)

    algorithm = "greedy_fallback"
    solver_status = "FALLBACK_NO_ORTOOLS"
    try:
        allocations, remaining = _cp_sat_allocate(request, eligible_lots, rows)
        algorithm = "google_ortools_cp_sat"
        solver_status = "OPTIMAL_OR_FEASIBLE_FOR_MODEL"
    except ImportError:
        allocations, remaining = _greedy_allocate(request, eligible_lots, rows)
    except Exception as exc:
        allocations, remaining = _greedy_allocate(request, eligible_lots, rows)
        solver_status = f"FALLBACK_AFTER_SOLVER_ERROR: {type(exc).__name__}"

    # Add explicit reasons for lots with no feasible route or no compatible recipient.
    allocated_by_lot: dict[str, int] = {}
    for allocation in allocations:
        allocated_by_lot[allocation.lot_id] = allocated_by_lot.get(allocation.lot_id, 0) + allocation.quantity

    unallocated: list[UnallocatedLot] = []
    row_lot_ids = {row["lot"].id for row in rows}
    for lot in eligible_lots:
        remainder = remaining.get(lot.id, lot.quantity)
        if remainder > 0:
            reason = "No eligible recipient/vehicle/time-window combination." if lot.id not in row_lot_ids else "Remaining quantity could not be assigned within current capacity constraints."
            unallocated.append(UnallocatedLot(lot_id=lot.id, quantity=remainder, reason=reason))

    total_allocated = sum(item.quantity for item in allocations)
    total_unallocated = sum(item.quantity for item in unallocated)
    comparison = (
        "Comparison uses the same feasible candidate pairs and a simple nearest-feasible heuristic. "
        "Travel minutes use straight-line Haversine distance divided by a configurable average speed; "
        "they are not road-network or live-traffic ETAs. This is a demo baseline, not evidence of real-world savings."
    )
    return PlanResponse(
        algorithm=algorithm,
        solver_status=solver_status,
        allocations=allocations,
        unallocated=unallocated,
        blocked_or_held=held,
        total_allocated=total_allocated,
        total_unallocated=total_unallocated,
        baseline_nearest_first_allocated=baseline,
        comparison_note=comparison,
        generated_at=request.now,
    )
