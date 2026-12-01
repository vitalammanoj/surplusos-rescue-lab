from app.ledger import InMemoryLedger


def test_ledger_verifies_after_append():
    ledger = InMemoryLedger()
    ledger.append("LOT-1", "CREATED", "donor", {"quantity": 10})
    ledger.append("LOT-1", "CONFIRMED", "donor", {"confirmed": True})
    assert ledger.verify()["valid"] is True


def test_ledger_detects_modified_payload():
    ledger = InMemoryLedger()
    ledger.append("LOT-1", "CREATED", "donor", {"quantity": 10})
    ledger.events[0].payload["quantity"] = 999
    assert ledger.verify()["valid"] is False
