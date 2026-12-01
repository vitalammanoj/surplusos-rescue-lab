from app.demo_data import demo_bundle
from app.schedule_ii import build_schedule_ii_record


def test_schedule_ii_draft_lists_missing_fields():
    data = demo_bundle("normal")
    record = build_schedule_ii_record(data["donations"][0], data["recipients"][0], 10)
    assert record["record_type"] == "SCHEDULE_II_ALIGNED_DRAFT"
    assert "batch_number" in record["missing_fields_for_review"]
    assert record["complete_for_review"] is False
