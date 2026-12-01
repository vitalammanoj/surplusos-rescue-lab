from __future__ import annotations
from datetime import datetime, timedelta, timezone

from .models import DonationLot, FoodKind, Recipient, Vehicle


def demo_bundle(scenario: str = "normal"):
    now = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    common = dict(
        donor_name="Campus Central Kitchen", donor_address="Demo Campus, India",
        food_kind=FoodKind.PREPARED, quantity=40, unit="portions", category="prepared_veg",
        vegetarian=True, is_perishable=True, handling_profile="hot_hold", handling_profile_verified=True,
        is_unserved=True, donor_declared_safe=True,
        donor_confirmed=True, coordinator_reviewed=True, packaging_adequate=True,
        perishable_nonperishable_segregated=True, stored_hygienically=True,
        kept_separate_from_waste=True, advance_notice_sent=True,
        food_name="Vegetable rice meal", source_name="Campus Central Kitchen",
        prepared_at=now - timedelta(minutes=25), last_consumption_at=now + timedelta(hours=2),
        temperature_c_at_handover=63.0, donor_lat=16.5062, donor_lon=80.6480,
    )
    lot = DonationLot(id="LOT-001", **common)

    if scenario == "missing_evidence":
        lot = lot.model_copy(update={"id": "LOT-002", "last_consumption_at": None, "coordinator_reviewed": False})
    elif scenario == "unsafe_declared":
        lot = lot.model_copy(update={"id": "LOT-003", "donor_declared_safe": False})
    elif scenario == "urgent":
        lot = lot.model_copy(update={"id": "LOT-004", "quantity": 55, "last_consumption_at": now + timedelta(minutes=55)})

    recipients = [
        Recipient(id="NGO-01", name="Hope Community Kitchen", address="Demo Area A", lat=16.5150, lon=80.6300,
                  accepts_categories=["prepared_veg"], vegetarian_only=True, demand_remaining=25, storage_capacity=30,
                  registration_verified=True, facilities_verified=True, open_from=now-timedelta(minutes=15),
                  open_until=now+timedelta(hours=3), recent_received_quantity=65,
                  supported_handling_profiles=["ambient", "hot_hold"]),
        Recipient(id="NGO-02", name="Care Centre", address="Demo Area B", lat=16.4900, lon=80.6650,
                  accepts_categories=["prepared_veg"], vegetarian_only=False, demand_remaining=30, storage_capacity=40,
                  registration_verified=True, facilities_verified=True, open_from=now-timedelta(minutes=15),
                  open_until=now+timedelta(hours=3), recent_received_quantity=10,
                  supported_handling_profiles=["ambient", "hot_hold"]),
        Recipient(id="NGO-03", name="Community Shelter", address="Demo Area C", lat=16.5200, lon=80.6750,
                  accepts_categories=["packaged", "prepared_veg"], vegetarian_only=False, demand_remaining=20, storage_capacity=25,
                  registration_verified=True, facilities_verified=True, open_from=now-timedelta(minutes=15),
                  open_until=now+timedelta(hours=3), recent_received_quantity=25,
                  supported_handling_profiles=["ambient", "hot_hold"]),
    ]
    vehicles = [
        Vehicle(id="VAN-01", name="Insulated Van", lat=16.5000, lon=80.6500, capacity=40,
                available_from=now-timedelta(minutes=5), available_until=now+timedelta(hours=3),
                supported_handling_profiles=["ambient", "hot_hold", "chilled"]),
        Vehicle(id="VAN-02", name="Insulated Van 2", lat=16.5100, lon=80.6550, capacity=30,
                available_from=now-timedelta(minutes=5), available_until=now+timedelta(hours=3),
                supported_handling_profiles=["ambient", "hot_hold", "chilled"]),
    ]
    return {"now": now, "donations": [lot], "recipients": recipients, "vehicles": vehicles}
