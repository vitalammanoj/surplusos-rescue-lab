from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class FoodKind(str, Enum):
    PACKAGED = "packaged"
    PREPARED = "prepared"


class HandlingProfile(str, Enum):
    AMBIENT = "ambient"
    HOT_HOLD = "hot_hold"
    CHILLED = "chilled"
    FROZEN = "frozen"


class PolicyStatus(str, Enum):
    ELIGIBLE = "eligible"
    NEEDS_INFORMATION = "needs_information"
    BLOCKED = "blocked"


class RuleOutcome(str, Enum):
    PASS = "pass"
    NEEDS_INFORMATION = "needs_information"
    FAIL = "fail"


class DonationLot(BaseModel):
    """A donor-declared food lot. This model stores evidence; it does not certify safety."""

    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(min_length=1)
    donor_name: str = Field(min_length=1)
    donor_address: str = Field(min_length=1)
    food_name: Optional[str] = None
    food_kind: FoodKind
    quantity: int = Field(gt=0, le=100_000)
    unit: str = Field(default="portions", min_length=1, max_length=24)
    category: str = Field(default="prepared_veg", min_length=1)
    vegetarian: Optional[bool] = None
    is_perishable: Optional[bool] = None
    handling_profile: Optional[HandlingProfile] = None
    handling_profile_verified: bool = False
    urgency: int = Field(default=2, ge=1, le=3, description="Coordinator-assigned urgency tier; 1=normal, 3=highest.")

    # Core declarations and handling evidence. None means unknown/missing.
    is_unserved: Optional[bool] = None
    donor_declared_safe: Optional[bool] = None
    donor_confirmed: bool = False
    coordinator_reviewed: bool = False
    packaging_adequate: Optional[bool] = None
    perishable_nonperishable_segregated: Optional[bool] = None
    stored_hygienically: Optional[bool] = None
    kept_separate_from_waste: Optional[bool] = None
    advance_notice_sent: Optional[bool] = None

    # Packaged-food label evidence.
    original_label_complete: Optional[bool] = None
    label_not_masked: Optional[bool] = None
    manufacturer_information: Optional[str] = None
    ingredients_list_present: Optional[bool] = None
    batch_number: Optional[str] = None
    manufacture_date: Optional[datetime] = None
    expiry_at: Optional[datetime] = None

    # Prepared-food label/evidence.
    source_name: Optional[str] = None
    prepared_at: Optional[datetime] = None
    last_consumption_at: Optional[datetime] = None

    # Operational evidence; values are declarations/observations, not sensor certification.
    temperature_c_at_handover: Optional[float] = None
    donor_lat: Optional[float] = None
    donor_lon: Optional[float] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now().astimezone())

    @field_validator("donor_lat")
    @classmethod
    def validate_lat(cls, value: Optional[float]) -> Optional[float]:
        if value is not None and not -90 <= value <= 90:
            raise ValueError("donor_lat must be between -90 and 90")
        return value

    @field_validator("donor_lon")
    @classmethod
    def validate_lon(cls, value: Optional[float]) -> Optional[float]:
        if value is not None and not -180 <= value <= 180:
            raise ValueError("donor_lon must be between -180 and 180")
        return value

    @model_validator(mode="after")
    def validate_time_order(self):
        if self.prepared_at and self.last_consumption_at:
            if self.last_consumption_at <= self.prepared_at:
                raise ValueError("last_consumption_at must be after prepared_at")
        if self.manufacture_date and self.expiry_at:
            if self.expiry_at <= self.manufacture_date:
                raise ValueError("expiry_at must be after manufacture_date")
        return self

    @property
    def use_by_at(self) -> Optional[datetime]:
        if self.food_kind == FoodKind.PREPARED or self.food_kind == FoodKind.PREPARED.value:
            return self.last_consumption_at
        return self.expiry_at


class Recipient(BaseModel):
    id: str
    name: str
    address: str
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    accepts_categories: list[str] = Field(default_factory=list)
    vegetarian_only: bool = False
    demand_remaining: int = Field(gt=0)
    storage_capacity: int = Field(gt=0)
    registration_verified: bool = False
    facilities_verified: bool = False
    open_from: datetime
    open_until: datetime
    recent_received_quantity: int = Field(default=0, ge=0)
    supported_handling_profiles: list[str] = Field(default_factory=lambda: ["ambient", "hot_hold"])

    @model_validator(mode="after")
    def validate_window(self):
        if self.open_until <= self.open_from:
            raise ValueError("open_until must be after open_from")
        return self


class Vehicle(BaseModel):
    id: str
    name: str
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    capacity: int = Field(gt=0)
    available_from: datetime
    available_until: datetime
    supported_handling_profiles: list[str] = Field(default_factory=lambda: ["ambient"])

    @model_validator(mode="after")
    def validate_window(self):
        if self.available_until <= self.available_from:
            raise ValueError("available_until must be after available_from")
        return self


class RuleResult(BaseModel):
    rule_id: str
    outcome: RuleOutcome
    message: str
    legal_reference: str
    evidence_field: Optional[str] = None


class PolicyEvaluation(BaseModel):
    lot_id: str
    status: PolicyStatus
    policy_pack: str
    policy_version: str
    evaluated_at: datetime
    results: list[RuleResult]
    disclaimer: str = (
        "Decision-support output only. This is not a food-safety certificate, legal opinion, "
        "or substitute for qualified human assessment."
    )


class Allocation(BaseModel):
    lot_id: str
    recipient_id: str
    recipient_name: str
    vehicle_id: str
    vehicle_name: str
    quantity: int
    estimated_minutes: int
    estimated_arrival: datetime
    score_breakdown: dict[str, float | int | str]
    explanation: str


class UnallocatedLot(BaseModel):
    lot_id: str
    quantity: int
    reason: str


class PlanRequest(BaseModel):
    donations: list[DonationLot]
    recipients: list[Recipient]
    vehicles: list[Vehicle]
    now: datetime
    average_speed_kmph: float = Field(default=20.0, gt=1, le=100)
    safety_buffer_minutes: int = Field(default=15, ge=0, le=240)
    max_solver_seconds: float = Field(default=2.0, gt=0, le=10)


class PlanResponse(BaseModel):
    algorithm: str
    solver_status: str
    allocations: list[Allocation]
    unallocated: list[UnallocatedLot]
    blocked_or_held: list[PolicyEvaluation]
    total_allocated: int
    total_unallocated: int
    baseline_nearest_first_allocated: int
    comparison_note: str
    generated_at: datetime


class LedgerEvent(BaseModel):
    sequence: int
    entity_id: str
    event_type: str
    actor: str
    payload: dict
    occurred_at: datetime
    previous_hash: str
    event_hash: str


class CreateLotRequest(BaseModel):
    lot: DonationLot
    actor: str = "donor"


class ScheduleIIRequest(BaseModel):
    lot: DonationLot
    recipient: Recipient
    quantity_distributed: int = Field(ge=0)
    distribution_date: Optional[datetime] = None
