from datetime import datetime, timezone
from typing import Any
from uuid import UUID, uuid4
from pydantic import BaseModel, Field, ConfigDict

class TelemetryRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    asset_id: str = Field(min_length=1, max_length=128)
    metric: str = Field(min_length=1, max_length=128)
    value: float
    unit: str = Field(min_length=1, max_length=32)
    observed_at: datetime

class IngestionRequest(BaseModel):
    contract_name: str = "industrial.telemetry"
    contract_version: int = 1
    records: list[TelemetryRecord] = Field(min_length=1, max_length=1000)
    source: str = Field(default="api", max_length=128)

class IngestionAccepted(BaseModel):
    ingestion_id: UUID
    event_id: UUID
    status: str
    accepted_at: datetime

class DomainEvent(BaseModel):
    event_id: UUID = Field(default_factory=uuid4)
    tenant_id: str
    event_type: str
    schema_version: int
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    payload: dict[str, Any]
