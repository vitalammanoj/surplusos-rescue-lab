from datetime import datetime, timedelta, timezone

from app.demo_data import demo_bundle
from app.models import PolicyStatus
from app.policy import evaluate_lot


def test_complete_confirmed_prepared_lot_is_eligible():
    data = demo_bundle("normal")
    result = evaluate_lot(data["donations"][0], data["now"])
    assert result.status == PolicyStatus.ELIGIBLE


def test_missing_prepared_food_fields_needs_information():
    data = demo_bundle("missing_evidence")
    result = evaluate_lot(data["donations"][0], data["now"])
    assert result.status == PolicyStatus.NEEDS_INFORMATION


def test_donor_declares_food_unsafe_is_blocked():
    data = demo_bundle("unsafe_declared")
    result = evaluate_lot(data["donations"][0], data["now"])
    assert result.status == PolicyStatus.BLOCKED


def test_expired_prepared_lot_is_blocked():
    data = demo_bundle("normal")
    lot = data["donations"][0].model_copy(update={"last_consumption_at": data["now"] - timedelta(minutes=1)})
    result = evaluate_lot(lot, data["now"])
    assert result.status == PolicyStatus.BLOCKED


def test_missing_original_packaged_label_is_not_eligible():
    from app.models import DonationLot, FoodKind
    now = datetime.now(timezone.utc)
    lot = DonationLot(
        id="PKG-1", donor_name="Market", donor_address="A", food_kind=FoodKind.PACKAGED,
        quantity=10, category="packaged", is_unserved=True, donor_declared_safe=True,
        donor_confirmed=True, coordinator_reviewed=True, packaging_adequate=True,
        segregated_from_other_food=True, stored_hygienically=True, kept_separate_from_waste=True,
        advance_notice_sent=True, original_label_complete=False, label_not_masked=True,
        manufacturer_information="Maker", ingredients_list_present=True,
        expiry_at=now + timedelta(days=3),
    )
    assert evaluate_lot(lot, now).status == PolicyStatus.BLOCKED


def test_unreviewed_handling_profile_is_held_not_blocked():
    data = demo_bundle("normal")
    lot = data["donations"][0].model_copy(update={"handling_profile_verified": False})
    result = evaluate_lot(lot, data["now"])
    assert result.status == PolicyStatus.NEEDS_INFORMATION
