import hashlib
import json
from typing import Any


def canonical_payload_hash(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode()).hexdigest()

def idempotency_fingerprint(tenant_id: str, key: str, payload: dict[str, Any]) -> str:
    """Bind an idempotency key to both tenant and request body."""
    return hashlib.sha256(f"{tenant_id}:{key}:{canonical_payload_hash(payload)}".encode()).hexdigest()
