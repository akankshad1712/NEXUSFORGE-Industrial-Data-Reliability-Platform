from datetime import UTC, datetime

import pytest

from nexusforge.application.outbox import (
    OutboxMessage,
    OutboxRepository,
)


def create_message():
    return OutboxMessage(
        id="msg-001",
        tenant_id="tenant-a",
        topic="orders",
        key="order-001",
        payload={"order_id": "order-001"},
        created_at=datetime.now(UTC),
    )


def test_outbox_message_defaults():
    message = create_message()

    assert message.id == "msg-001"
    assert message.tenant_id == "tenant-a"
    assert message.topic == "orders"
    assert message.published_at is None
    assert message.attempts == 0


def test_outbox_message_custom_status():
    published_at = datetime.now(UTC)

    message = OutboxMessage(
        id="msg-002",
        tenant_id="tenant-b",
        topic="payments",
        key="payment-001",
        payload={"amount": 500},
        created_at=datetime.now(UTC),
        published_at=published_at,
        attempts=3,
    )

    assert message.published_at == published_at
    assert message.attempts == 3


def test_repository_add_is_not_implemented():
    repository = OutboxRepository()

    with pytest.raises(NotImplementedError):
        repository.add(create_message())


def test_repository_claim_batch_is_not_implemented():
    repository = OutboxRepository()

    with pytest.raises(NotImplementedError):
        repository.claim_batch(10)


def test_repository_mark_published_is_not_implemented():
    repository = OutboxRepository()

    with pytest.raises(NotImplementedError):
        repository.mark_published("msg-001")