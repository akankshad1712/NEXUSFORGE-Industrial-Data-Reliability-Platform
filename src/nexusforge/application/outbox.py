from dataclasses import dataclass
from datetime import datetime


@dataclass
class OutboxMessage:
    id: str
    tenant_id: str
    topic: str
    key: str
    payload: dict
    created_at: datetime
    published_at: datetime | None = None
    attempts: int = 0

class OutboxRepository:
    """Port: implementation must claim rows safely (e.g. FOR UPDATE SKIP LOCKED)."""
    def add(self, message: OutboxMessage) -> None:
        raise NotImplementedError
    def claim_batch(self, limit: int) -> list[OutboxMessage]:
        raise NotImplementedError
    def mark_published(self, message_id: str) -> None:
        raise NotImplementedError
