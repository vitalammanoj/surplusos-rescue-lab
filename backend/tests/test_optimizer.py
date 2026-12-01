from app.demo_data import demo_bundle
from app.models import PlanRequest
from app.optimizer import create_plan


def test_planner_never_allocates_ineligible_lot():
    data = demo_bundle("unsafe_declared")
    response = create_plan(PlanRequest(**data))
    assert response.total_allocated == 0
    assert len(response.blocked_or_held) == 1


def test_planner_allocates_only_within_caps():
    data = demo_bundle("normal")
    response = create_plan(PlanRequest(**data))
    lot = data["donations"][0]
    assert response.total_allocated <= lot.quantity
    assert response.total_allocated > 0
    for allocation in response.allocations:
        recipient = next(r for r in data["recipients"] if r.id == allocation.recipient_id)
        vehicle = next(v for v in data["vehicles"] if v.id == allocation.vehicle_id)
        assert allocation.quantity <= recipient.demand_remaining
        assert allocation.quantity <= recipient.storage_capacity
        assert allocation.quantity <= vehicle.capacity


def test_planner_does_not_assign_one_vehicle_twice_in_mvp():
    data = demo_bundle("normal")
    response = create_plan(PlanRequest(**data))
    used = [a.vehicle_id for a in response.allocations]
    assert len(used) == len(set(used))
