from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from .models import DonationLot, PolicyEvaluation, PolicyStatus, RuleOutcome, RuleResult

POLICY_PACK = "IN-FSSAI-SURPLUS-FOOD"
POLICY_VERSION = "2019-gazette-mapped-v1"


def _check(
    *,
    rule_id: str,
    value: Optional[bool],
    message: str,
    legal_reference: str,
    missing_message: Optional[str] = None,
    missing_outcome: RuleOutcome = RuleOutcome.NEEDS_INFORMATION,
) -> RuleResult:
    if value is True:
        outcome = RuleOutcome.PASS
        final_message = message
    elif value is False:
        outcome = RuleOutcome.FAIL
        final_message = message
    else:
        outcome = missing_outcome
        final_message = missing_message or f"Missing evidence: {message}"
    return RuleResult(
        rule_id=rule_id,
        outcome=outcome,
        message=final_message,
        legal_reference=legal_reference,
    )


def evaluate_lot(lot: DonationLot, now: Optional[datetime] = None) -> PolicyEvaluation:
    """Evaluate a lot against a conservative evidence checklist mapped to FSSAI 2019.

    Important: this is not an authoritative legal interpretation. Numeric food
    temperature/time thresholds are intentionally not inferred by this module.
    Those require category-specific validated handling policies and human review.
    """
    now = now or datetime.now(timezone.utc)
    results: list[RuleResult] = []

    # Regulation 4(3)-(4): donor must not distribute unsafe food and must hand it
    # over with enough time for consumption within shelf life.
    results.append(_check(
        rule_id="DONOR_UNSERVED_SURPLUS",
        value=lot.is_unserved,
        message="Food must be surplus, unused and not previously served.",
        missing_message="Confirm that the food is unused and has not been served.",
        legal_reference="FSSAI Recovery and Distribution of Surplus Food Regulations, 2019, Regulation 2(1)(d).",
    ))
    results.append(_check(
        rule_id="HANDLING_PROFILE_SELECTED",
        value=(lot.handling_profile is not None),
        message="A handling profile (ambient, hot-hold, chilled or frozen) is selected.",
        missing_message="Select the handling profile appropriate to this food lot.",
        legal_reference="FSSAI 2019, Schedule I, Parts 1(3) and 2(2): appropriate optimum temperature for perishable/non-perishable food.",
    ))
    if lot.handling_profile is None or not lot.handling_profile_verified:
        results.append(RuleResult(
            rule_id="HANDLING_PROFILE_REVIEWED",
            outcome=RuleOutcome.NEEDS_INFORMATION,
            message="A coordinator must select and review the handling profile against the food and storage/transport plan.",
            legal_reference="Product control mapped to FSSAI 2019, Schedule I, Parts 1(3) and 2(2).",
            evidence_field="handling_profile_verified",
        ))
    else:
        results.append(RuleResult(
            rule_id="HANDLING_PROFILE_REVIEWED",
            outcome=RuleOutcome.PASS,
            message="A coordinator reviewed the handling profile against the food and storage/transport plan.",
            legal_reference="Product control mapped to FSSAI 2019, Schedule I, Parts 1(3) and 2(2).",
            evidence_field="handling_profile_verified",
        ))
    results.append(_check(
        rule_id="HANDOVER_TEMPERATURE_RECORDED",
        value=(lot.temperature_c_at_handover is not None),
        message="Food temperature at handover is recorded.",
        missing_message="Record the food temperature at handover for traceability.",
        legal_reference="FSSAI 2019, Schedule II(9).",
    ))

    results.append(_check(
        rule_id="DONOR_SAFE_DECLARATION",
        value=lot.donor_declared_safe,
        message="Donor has declared the food safe for donation.",
        missing_message="A donor safety declaration is required; AI cannot make this declaration.",
        legal_reference="FSSAI 2019, Regulation 4(3).",
    ))
    if lot.donor_declared_safe is False:
        results[-1] = results[-1].model_copy(update={"outcome": RuleOutcome.FAIL})

    # Schedule I, Part 1: donor handling and segregation requirements.
    handling_checks = [
        ("PACKAGING_ADEQUATE", lot.packaging_adequate, "Food is appropriately packed to avoid contamination during handling and storage.", "Schedule I, Part 1(2)."),
        ("SEGREGATED_FOOD", lot.perishable_nonperishable_segregated, "Perishable and non-perishable food is appropriately segregated.", "Schedule I, Part 1(1)."),
        ("HYGIENIC_STORAGE", lot.stored_hygienically, "Donor confirms hygienic storage at an appropriate temperature.", "Schedule I, Part 1(3)."),
        ("SEPARATE_FROM_WASTE", lot.kept_separate_from_waste, "Food was kept separate from waste and other products.", "Schedule I, Part 1(4)."),
        ("ADVANCE_NOTICE", lot.advance_notice_sent, "Advance notice was given to support timely distribution within shelf life.", "Schedule I, Part 1(5)."),
    ]
    for rule_id, value, message, reference in handling_checks:
        result = _check(
            rule_id=rule_id,
            value=value,
            message=message,
            missing_message=f"Confirm: {message}",
            legal_reference=f"FSSAI 2019, {reference}",
        )
        # An explicit negative declaration is a hard stop for the demo policy;
        # a missing declaration is held for review, not assumed to be false.
        results.append(result)

    if not lot.donor_confirmed:
        results.append(RuleResult(
            rule_id="DONOR_CONFIRMATION",
            outcome=RuleOutcome.NEEDS_INFORMATION,
            message="Donor must review and confirm every AI-extracted or manually entered field.",
            legal_reference="Product control: human confirmation before dispatch; not presented as a separate FSSAI clause.",
            evidence_field="donor_confirmed",
        ))
    else:
        results.append(RuleResult(
            rule_id="DONOR_CONFIRMATION",
            outcome=RuleOutcome.PASS,
            message="Donor confirmed the submitted information.",
            legal_reference="Product control: human confirmation before dispatch.",
            evidence_field="donor_confirmed",
        ))

    if not lot.coordinator_reviewed:
        results.append(RuleResult(
            rule_id="COORDINATOR_REVIEW",
            outcome=RuleOutcome.NEEDS_INFORMATION,
            message="An authorised coordinator must review the evidence before the lot is eligible for planning.",
            legal_reference="Product control: human review; not a claim that FSSAI mandates this exact software workflow.",
            evidence_field="coordinator_reviewed",
        ))
    else:
        results.append(RuleResult(
            rule_id="COORDINATOR_REVIEW",
            outcome=RuleOutcome.PASS,
            message="Coordinator review is recorded.",
            legal_reference="Product control: human review.",
            evidence_field="coordinator_reviewed",
        ))

    # Regulation 6: different mandatory label fields for pre-packed and prepared food.
    if lot.food_kind == "packaged":
        results.extend([
            _check(rule_id="PACKAGED_ORIGINAL_LABEL", value=lot.original_label_complete,
                   message="Complete original label is present.", missing_message="Confirm and capture the complete original label.",
                   legal_reference="FSSAI 2019, Regulation 6(2)."),
            _check(rule_id="PACKAGED_LABEL_UNMASKED", value=lot.label_not_masked,
                   message="Original label information is not masked.", missing_message="Confirm that no required label information is masked.",
                   legal_reference="FSSAI 2019, Regulation 6(4)."),
            _check(rule_id="PACKAGED_MANUFACTURER", value=bool(lot.manufacturer_information),
                   message="Manufacturer information is recorded.", missing_message="Record manufacturer information from the original label.",
                   legal_reference="FSSAI 2019, Regulation 6(2)."),
            _check(rule_id="PACKAGED_INGREDIENTS", value=lot.ingredients_list_present,
                   message="Ingredients list is present on the original label.", missing_message="Confirm the ingredients list is present.",
                   legal_reference="FSSAI 2019, Regulation 6(2)."),
        ])
        if lot.expiry_at is None:
            results.append(RuleResult(rule_id="PACKAGED_EXPIRY", outcome=RuleOutcome.NEEDS_INFORMATION,
                message="Record the expiry date from the original label.", legal_reference="FSSAI 2019, Regulation 6(2).", evidence_field="expiry_at"))
        elif lot.expiry_at <= now:
            results.append(RuleResult(rule_id="PACKAGED_EXPIRY", outcome=RuleOutcome.FAIL,
                message="The recorded expiry time has passed; the lot is blocked from planning.", legal_reference="FSSAI 2019, Regulations 4(4) and 5(3).", evidence_field="expiry_at"))
        else:
            results.append(RuleResult(rule_id="PACKAGED_EXPIRY", outcome=RuleOutcome.PASS,
                message="Recorded expiry time is in the future. This does not independently establish food safety.", legal_reference="FSSAI 2019, Regulations 4(4) and 5(3).", evidence_field="expiry_at"))
    else:
        prepared_fields = [
            ("PREPARED_FOOD_NAME", lot.food_name, "Food name", "FSSAI 2019, Regulation 6(3)."),
            ("PREPARED_SOURCE", lot.source_name, "Food source", "FSSAI 2019, Regulation 6(3)."),
            ("PREPARED_VEG_STATUS", lot.vegetarian, "Vegetarian/non-vegetarian classification", "FSSAI 2019, Regulation 6(3)."),
            ("PREPARED_AT", lot.prepared_at, "Preparation date/time", "FSSAI 2019, Regulation 6(3)."),
            ("LAST_CONSUMPTION_AT", lot.last_consumption_at, "Last date/time of consumption", "FSSAI 2019, Regulation 6(3)."),
        ]
        for rule_id, value, label, reference in prepared_fields:
            present = value is not None and value != ""
            results.append(RuleResult(
                rule_id=rule_id,
                outcome=RuleOutcome.PASS if present else RuleOutcome.NEEDS_INFORMATION,
                message=f"{label} is recorded." if present else f"Record {label.lower()} for the prepared-food label.",
                legal_reference=reference,
                evidence_field=rule_id.lower(),
            ))
        if lot.last_consumption_at is not None:
            if lot.last_consumption_at <= now:
                outcome = RuleOutcome.FAIL
                message = "The last-consumption time has passed; the lot is blocked from planning."
            else:
                outcome = RuleOutcome.PASS
                message = "Recorded last-consumption time is in the future; this does not independently establish safety."
            results.append(RuleResult(rule_id="PREPARED_CONSUMPTION_WINDOW", outcome=outcome,
                message=message, legal_reference="FSSAI 2019, Regulations 4(4) and 5(3).", evidence_field="last_consumption_at"))

    # Explicit donor negatives on handling checks are treated as blocked by this
    # conservative product policy; missing evidence remains NEEDS_INFORMATION.
    hard_stop_ids = {"DONOR_UNSERVED_SURPLUS", "DONOR_SAFE_DECLARATION", "PACKAGING_ADEQUATE",
                     "SEGREGATED_FOOD", "HYGIENIC_STORAGE", "SEPARATE_FROM_WASTE"}
    for item in results:
        if item.rule_id in hard_stop_ids and item.outcome == RuleOutcome.FAIL:
            pass

    if any(item.outcome == RuleOutcome.FAIL for item in results):
        status = PolicyStatus.BLOCKED
    elif any(item.outcome == RuleOutcome.NEEDS_INFORMATION for item in results):
        status = PolicyStatus.NEEDS_INFORMATION
    else:
        status = PolicyStatus.ELIGIBLE

    return PolicyEvaluation(
        lot_id=lot.id,
        status=status,
        policy_pack=POLICY_PACK,
        policy_version=POLICY_VERSION,
        evaluated_at=now,
        results=results,
    )
