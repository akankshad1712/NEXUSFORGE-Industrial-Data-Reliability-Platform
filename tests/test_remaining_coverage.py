import json
import logging

from fastapi.testclient import TestClient

from nexusforge.infrastructure import observability, resilience
from nexusforge.main import app

client = TestClient(app)


def test_health_ready():
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "dependencies": "not_probed_in_local_stub",
    }


def test_successful_contract_lookup():
    response = client.get("/v1/contracts/industrial.telemetry/1")

    assert response.status_code == 200
    assert response.json()["name"] == "industrial.telemetry"
    assert response.json()["version"] == 1


def test_log_event_emits_structured_json(caplog):
    logger = logging.getLogger("nexusforge.test")

    with caplog.at_level(logging.INFO, logger="nexusforge.test"):
        observability.log_event(
            logger,
            "ingestion_completed",
            tenant_id="tenant-a",
            record_count=5,
        )

    logged_event = json.loads(caplog.records[-1].message)

    assert logged_event["event"] == "ingestion_completed"
    assert logged_event["tenant_id"] == "tenant-a"
    assert logged_event["record_count"] == 5


def test_circuit_breaker_allows_requests_after_recovery(monkeypatch):
    clock = [100.0]
    monkeypatch.setattr(resilience, "monotonic", lambda: clock[0])

    breaker = resilience.CircuitBreaker(
        failure_threshold=1,
        recovery_seconds=10,
    )

    breaker.record_failure()

    assert breaker.allow() is False

    clock[0] = 110.0

    assert breaker.allow() is True


def test_circuit_breaker_resets_after_success(monkeypatch):
    monkeypatch.setattr(resilience, "monotonic", lambda: 100.0)

    breaker = resilience.CircuitBreaker(
        failure_threshold=1,
        recovery_seconds=30,
    )

    breaker.record_failure()

    assert breaker.allow() is False

    breaker.record_success()

    assert breaker.failures == 0
    assert breaker.opened_at is None
    assert breaker.allow() is True
