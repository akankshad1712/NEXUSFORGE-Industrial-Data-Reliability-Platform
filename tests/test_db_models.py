
from datetime import UTC, datetime

from nexusforge.db.models import (
    Base,
    DeadLetter,
    Inbox,
    Ingestion,
    Outbox,
)


def test_all_database_tables_are_registered():
    assert set(Base.metadata.tables) == {
        "ingestions",
        "outbox",
        "inbox",
        "dead_letters",
    }


def test_ingestion_model_columns_and_constraints():
    table = Ingestion.__table__

    assert table.primary_key.columns.keys() == ["id"]
    assert "tenant_id" in table.columns
    assert "idempotency_key" in table.columns
    assert "payload_hash" in table.columns
    assert "status" in table.columns
    assert "created_at" in table.columns

    constraints = [
        constraint
        for constraint in table.constraints
        if constraint.name == "uq_ingestion_tenant_key"
    ]

    assert len(constraints) == 1
    assert {
        column.name for column in constraints[0].columns
    } == {"tenant_id", "idempotency_key"}


def test_outbox_model_columns_and_index():
    table = Outbox.__table__

    assert table.primary_key.columns.keys() == ["id"]
    assert "tenant_id" in table.columns
    assert "topic" in table.columns
    assert "message_key" in table.columns
    assert "payload" in table.columns
    assert "status" in table.columns
    assert "attempts" in table.columns
    assert "next_attempt_at" in table.columns
    assert table.columns["published_at"].nullable is True

    indexes = {index.name for index in table.indexes}
    assert "ix_outbox_pending" in indexes


def test_inbox_model_columns():
    table = Inbox.__table__

    assert table.primary_key.columns.keys() == ["event_id"]
    assert "tenant_id" in table.columns
    assert "processed_at" in table.columns


def test_dead_letter_model_columns():
    table = DeadLetter.__table__

    assert table.primary_key.columns.keys() == ["event_id"]
    assert "tenant_id" in table.columns
    assert "payload" in table.columns
    assert "error" in table.columns
    assert "attempts" in table.columns
    assert "quarantined_at" in table.columns


def test_ingestion_model_can_be_constructed():
    now = datetime.now(UTC)

    item = Ingestion(
        id="ing-001",
        tenant_id="tenant-a",
        idempotency_key="key-001",
        payload_hash="abc123",
        created_at=now,
    )

    assert item.id == "ing-001"
    assert item.tenant_id == "tenant-a"
    assert item.created_at == now


def test_outbox_model_can_be_constructed():
    now = datetime.now(UTC)

    item = Outbox(
        id="out-001",
        tenant_id="tenant-a",
        topic="telemetry",
        message_key="asset-001",
        payload={"temperature": 25.5},
        next_attempt_at=now,
    )

    assert item.id == "out-001"
    assert item.payload == {"temperature": 25.5}


def test_inbox_model_can_be_constructed():
    now = datetime.now(UTC)

    item = Inbox(
        event_id="event-001",
        tenant_id="tenant-a",
        processed_at=now,
    )

    assert item.event_id == "event-001"
    assert item.processed_at == now


def test_dead_letter_model_can_be_constructed():
    now = datetime.now(UTC)

    item = DeadLetter(
        event_id="event-002",
        tenant_id="tenant-a",
        payload={"record": "invalid"},
        error="Invalid event schema",
        attempts=3,
        quarantined_at=now,
    )

    assert item.event_id == "event-002"
    assert item.error == "Invalid event schema"
    assert item.attempts == 3
