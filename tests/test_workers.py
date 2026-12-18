from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest

from nexusforge.application.replay import ReplayCommand
from nexusforge.workers import outbox_dispatcher
from nexusforge.workers.consumer import handle_event
from nexusforge.workers.dlq import replay_dead_letter


class StopDispatch(Exception):
    """Stop the dispatch loop during tests."""


def test_consumer_processes_new_event():
    event = {"event_id": "event-001", "value": 42}
    inbox = Mock()
    inbox.already_processed.return_value = False
    processor = Mock()

    result = __import__(
        "asyncio"
    ).run(handle_event(event, inbox, processor))

    assert result == "processed"
    processor.apply.assert_called_once_with(event)
    inbox.mark_processed.assert_called_once_with("event-001")


def test_consumer_ignores_duplicate_event():
    event = {"event_id": "event-002"}
    inbox = Mock()
    inbox.already_processed.return_value = True
    processor = Mock()

    result = __import__(
        "asyncio"
    ).run(handle_event(event, inbox, processor))

    assert result == "duplicate_ignored"
    processor.apply.assert_not_called()
    inbox.mark_processed.assert_not_called()


def test_consumer_does_not_mark_event_when_processing_fails():
    event = {"event_id": "event-003"}
    inbox = Mock()
    inbox.already_processed.return_value = False
    processor = Mock()
    processor.apply.side_effect = RuntimeError("processing failed")

    with pytest.raises(RuntimeError, match="processing failed"):
        __import__("asyncio").run(handle_event(event, inbox, processor))

    inbox.mark_processed.assert_not_called()


def test_dlq_republishes_authorized_event():
    command = ReplayCommand(
        event_id="event-101",
        tenant_id="tenant-a",
        requested_by="operator",
        reason="Replay after source correction",
    )
    publisher = Mock()

    replay_dead_letter(command, "tenant-a", publisher)

    publisher.republish.assert_called_once_with(
        "event-101",
        "tenant-a",
        reason="Replay after source correction",
    )


def test_dlq_rejects_cross_tenant_replay():
    command = ReplayCommand(
        event_id="event-102",
        tenant_id="tenant-a",
        requested_by="operator",
        reason="Replay after source correction",
    )
    publisher = Mock()

    with pytest.raises(PermissionError, match="Cross-tenant replay is forbidden"):
        replay_dead_letter(command, "tenant-b", publisher)

    publisher.republish.assert_not_called()


def test_dlq_rejects_short_replay_reason():
    command = ReplayCommand(
        event_id="event-103",
        tenant_id="tenant-a",
        requested_by="operator",
        reason="too short",
    )
    publisher = Mock()

    with pytest.raises(ValueError, match="at least 12 characters"):
        replay_dead_letter(command, "tenant-a", publisher)

    publisher.republish.assert_not_called()


@pytest.mark.asyncio
async def test_dispatcher_publishes_and_marks_batch(monkeypatch):
    message = SimpleNamespace(
        id="outbox-001",
        topic="telemetry",
        key="asset-001",
        payload={"temperature": 25.5},
    )
    repository = Mock()
    repository.claim_batch.side_effect = [
        [message],
        StopDispatch,
    ]
    publisher = SimpleNamespace(publish=AsyncMock())

    with pytest.raises(StopDispatch):
        await outbox_dispatcher.dispatch_forever(repository, publisher)

    publisher.publish.assert_awaited_once_with(
        "telemetry",
        "asset-001",
        {"temperature": 25.5},
    )
    repository.mark_published.assert_called_once_with("outbox-001")


@pytest.mark.asyncio
async def test_dispatcher_waits_when_batch_is_empty(monkeypatch):
    repository = Mock()
    repository.claim_batch.return_value = []
    publisher = SimpleNamespace(publish=AsyncMock())
    sleep_calls = []

    async def stop_after_sleep(seconds):
        sleep_calls.append(seconds)
        raise StopDispatch

    monkeypatch.setattr(
        outbox_dispatcher,
        "asyncio",
        SimpleNamespace(sleep=stop_after_sleep),
    )

    with pytest.raises(StopDispatch):
        await outbox_dispatcher.dispatch_forever(
            repository,
            publisher,
            poll_seconds=0.25,
        )

    assert sleep_calls == [0.25]
    publisher.publish.assert_not_awaited()
    repository.mark_published.assert_not_called()


@pytest.mark.asyncio
async def test_dispatcher_logs_publish_failure_and_continues(caplog):
    message = SimpleNamespace(
        id="outbox-002",
        topic="telemetry",
        key="asset-002",
        payload={"temperature": 30.0},
    )
    repository = Mock()
    repository.claim_batch.side_effect = [
        [message],
        StopDispatch,
    ]
    publisher = SimpleNamespace(
        publish=AsyncMock(side_effect=RuntimeError("broker unavailable"))
    )

    with pytest.raises(StopDispatch):
        await outbox_dispatcher.dispatch_forever(repository, publisher)

    assert "outbox_publish_failed" in caplog.text
    repository.mark_published.assert_not_called()

@pytest.mark.asyncio
async def test_dispatcher_continues_after_empty_batch(monkeypatch):
    repository = Mock()
    repository.claim_batch.side_effect = [
        [],
        StopDispatch,
    ]
    publisher = SimpleNamespace(publish=AsyncMock())
    sleep = AsyncMock()

    monkeypatch.setattr(
        outbox_dispatcher.asyncio,
        "sleep",
        sleep,
    )

    with pytest.raises(StopDispatch):
        await outbox_dispatcher.dispatch_forever(
            repository,
            publisher,
            poll_seconds=0.25,
        )

    sleep.assert_awaited_once_with(0.25)
    assert repository.claim_batch.call_count == 2
    publisher.publish.assert_not_awaited()
