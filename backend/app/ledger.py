from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from typing import Any

from .models import LedgerEvent

GENESIS_HASH = "0" * 64


class InMemoryLedger:
    """Demo tamper-evident hash chain. Not immutable or a substitute for secure storage."""

    def __init__(self) -> None:
        self.events: list[LedgerEvent] = []

    @staticmethod
    def _canonical(value: Any) -> str:
        return json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)

    def append(self, entity_id: str, event_type: str, actor: str, payload: dict[str, Any]) -> LedgerEvent:
        previous_hash = self.events[-1].event_hash if self.events else GENESIS_HASH
        occurred_at = datetime.now(timezone.utc)
        body = {
            "sequence": len(self.events) + 1,
            "entity_id": entity_id,
            "event_type": event_type,
            "actor": actor,
            "payload": payload,
            "occurred_at": occurred_at.isoformat(),
            "previous_hash": previous_hash,
        }
        event_hash = hashlib.sha256(self._canonical(body).encode("utf-8")).hexdigest()
        event = LedgerEvent(**body, event_hash=event_hash)
        self.events.append(event)
        return event

    def verify(self) -> dict[str, Any]:
        previous_hash = GENESIS_HASH
        for index, event in enumerate(self.events, start=1):
            body = {
                "sequence": event.sequence,
                "entity_id": event.entity_id,
                "event_type": event.event_type,
                "actor": event.actor,
                "payload": event.payload,
                "occurred_at": event.occurred_at.isoformat(),
                "previous_hash": previous_hash,
            }
            expected = hashlib.sha256(self._canonical(body).encode("utf-8")).hexdigest()
            if event.previous_hash != previous_hash or event.event_hash != expected:
                return {"valid": False, "failed_sequence": index}
            previous_hash = event.event_hash
        return {"valid": True, "events_checked": len(self.events), "head_hash": previous_hash}
