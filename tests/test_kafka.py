from unittest.mock import AsyncMock, Mock

import pytest

from nexusforge.infrastructure import kafka


@pytest.mark.asyncio
async def test_kafka_publisher_start_publish_and_stop(monkeypatch):
    producer = AsyncMock()
    producer_factory = Mock(return_value=producer)

    monkeypatch.setattr(kafka, "AIOKafkaProducer", producer_factory)

    publisher = kafka.KafkaEventPublisher("localhost:19092")

    assert publisher.producer is None

    await publisher.start()

    producer_factory.assert_called_once_with(
        bootstrap_servers="localhost:19092",
        enable_idempotence=True,
        acks="all",
        compression_type="gzip",
    )
    producer.start.assert_awaited_once()

    await publisher.publish(
        "telemetry",
        "asset-001",
        {"temperature": 25.5},
    )

    producer.send_and_wait.assert_awaited_once_with(
        "telemetry",
        key=b"asset-001",
        value=b'{"temperature": 25.5}',
    )

    await publisher.stop()

    producer.stop.assert_awaited_once()
    assert publisher.producer is None


@pytest.mark.asyncio
async def test_publish_before_start_raises_error():
    publisher = kafka.KafkaEventPublisher("localhost:19092")

    with pytest.raises(RuntimeError, match="Kafka producer is not started"):
        await publisher.publish("telemetry", "asset-001", {"value": 10})


@pytest.mark.asyncio
async def test_stop_without_starting_is_safe():
    publisher = kafka.KafkaEventPublisher("localhost:19092")

    await publisher.stop()

    assert publisher.producer is None
