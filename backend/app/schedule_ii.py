from __future__ import annotations

from datetime import datetime
from typing import Optional

from .models import DonationLot, Recipient

SCHEDULE_II_FIELDS = [
    "food_donor_name_and_address",
    "surplus_food_distribution_organisation_name_and_address",
    "donation_date",
    "food_product_name",
    "batch_number",
    "manufacturing_date",
    "best_before_or_expiry_date",
    "quantity_donated",
    "food_temperature",
    "quantity_distributed",
    "distribution_area",
    "distribution_date",
]


def build_schedule_ii_record(
    lot: DonationLot,
    recipient: Recipient,
    quantity_distributed: int,
    distribution_date: Optional[datetime] = None,
) -> dict:
    """Create a Schedule-II-aligned record draft and list missing fields.

    This is an export aid only. It is not an official FSSAI filing and does not
    determine whether every field is applicable in every food category.
    A coordinator must review and complete the record.
    """
    values = {
        "food_donor_name_and_address": f"{lot.donor_name}, {lot.donor_address}".strip(", "),
        "surplus_food_distribution_organisation_name_and_address": f"{recipient.name}, {recipient.address}".strip(", "),
        "donation_date": lot.created_at.isoformat() if lot.created_at else None,
        "food_product_name": lot.food_name,
        "batch_number": lot.batch_number,
        "manufacturing_date": lot.manufacture_date.isoformat() if lot.manufacture_date else None,
        "best_before_or_expiry_date": (lot.expiry_at or lot.last_consumption_at).isoformat() if (lot.expiry_at or lot.last_consumption_at) else None,
        "quantity_donated": lot.quantity,
        "food_temperature": lot.temperature_c_at_handover,
        "quantity_distributed": quantity_distributed,
        "distribution_area": recipient.address,
        "distribution_date": distribution_date.isoformat() if distribution_date else None,
    }
    missing = [field for field in SCHEDULE_II_FIELDS if values.get(field) is None or values.get(field) == ""]
    return {
        "record_type": "SCHEDULE_II_ALIGNED_DRAFT",
        "values": values,
        "missing_fields_for_review": missing,
        "complete_for_review": len(missing) == 0,
        "legal_reference": "FSSAI Recovery and Distribution of Surplus Food Regulations, 2019, Regulation 7 and Schedule II.",
        "disclaimer": "Draft record only; not an official filing or legal compliance certification. Review applicability and complete missing information.",
    }
