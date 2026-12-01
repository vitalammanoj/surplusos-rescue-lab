"""Optional Hypothesis properties; skipped when Hypothesis is not installed."""
import pytest
hypothesis = pytest.importorskip("hypothesis")
from hypothesis import given, settings, strategies as st

from app.demo_data import demo_bundle
from app.models import PlanRequest
from app.optimizer import create_plan


@given(quantity=st.integers(min_value=1, max_value=500))
@settings(max_examples=30, deadline=None)
def test_allocator_never_allocates_more_than_donation(quantity):
    data = demo_bundle("normal")
    data["donations"][0] = data["donations"][0].model_copy(update={"quantity": quantity})
    result = create_plan(PlanRequest(**data))
    assert result.total_allocated <= quantity


@given(unsafe=st.booleans())
@settings(max_examples=10, deadline=None)
def test_explicit_unsafe_lot_is_never_allocated(unsafe):
    data = demo_bundle("normal")
    data["donations"][0] = data["donations"][0].model_copy(update={"donor_declared_safe": unsafe})
    result = create_plan(PlanRequest(**data))
    if unsafe is False:
        assert result.total_allocated == 0
