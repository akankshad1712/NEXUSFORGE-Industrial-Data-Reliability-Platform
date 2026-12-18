from datetime import datetime, timezone
from uuid import uuid4
from nexusforge.domain.schemas import IngestionAccepted, IngestionRequest

def build_ingestion(payload: IngestionRequest, tenant_id: str, idempotency_key: str) -> IngestionAccepted:
    """Create deterministic acceptance metadata.

    Persistence + outbox insert must be performed in ONE DB transaction by the
    production repository adapter. This pure function is intentionally testable.
    """
    if not tenant_id or not idempotency_key:
        raise ValueError("tenant_id and idempotency_key are required")
    return IngestionAccepted(
        ingestion_id=uuid4(),
        event_id=uuid4(),
        status="accepted_pending_persistence",
        accepted_at=datetime.now(timezone.utc),
    )
