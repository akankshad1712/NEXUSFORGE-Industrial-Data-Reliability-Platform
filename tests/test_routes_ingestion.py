
from datetime import UTC, datetime

from fastapi.testclient import TestClient

from nexusforge.application.ingestion import build_ingestion
from nexusforge.domain.schemas import IngestionRequest
from nexusforge.main import app

client = TestClient(app)


def valid_payload():
    return {
        "contract_name": "industrial.telemetry",
        "contract_version": 1,
        "records": [
            {
                "asset_id": "asset-001",
                "metric": "temperature",
                "value": 25.5,
                "unit": "C",
                "observed_at": datetime.now(UTC).isoformat(),
            }
        ],
        "source": "test",
    }


def test_create_ingestion_success():
    response = client.post(
        "/v1/ingestions",
        json=valid_payload(),
        headers={
            "x-tenant-id": "tenant-a",
            "idempotency-key": "request-001",
        },
    )

    assert response.status_code == 202
    body = response.json()
    assert body["status"] == "accepted_pending_persistence"
    assert body["ingestion_id"]
    assert body["event_id"]
    assert body["accepted_at"]


def test_create_ingestion_rejects_blank_tenant():
    response = client.post(
        "/v1/ingestions",
        json=valid_payload(),
        headers={
            "x-tenant-id": " ",
            "idempotency-key": "request-001",
        },
    )

    assert response.status_code == 400


def test_create_ingestion_rejects_blank_idempotency_key():
    response = client.post(
        "/v1/ingestions",
        json=valid_payload(),
        headers={
            "x-tenant-id": "tenant-a",
            "idempotency-key": " ",
        },
    )

    assert response.status_code == 400


def test_create_ingestion_requires_headers():
    response = client.post(
        "/v1/ingestions",
        json=valid_payload(),
    )

    assert response.status_code == 422


def test_create_ingestion_rejects_empty_records():
    payload = valid_payload()
    payload["records"] = []

    response = client.post(
        "/v1/ingestions",
        json=payload,
        headers={
            "x-tenant-id": "tenant-a",
            "idempotency-key": "request-002",
        },
    )

    assert response.status_code == 422


def test_get_unknown_contract_returns_404():
    response = client.get("/v1/contracts/unknown.contract/999")

    assert response.status_code == 404


def test_build_ingestion_rejects_empty_tenant():
    payload = IngestionRequest(**valid_payload())

    try:
        build_ingestion(payload, "", "key-001")
    except ValueError as exc:
        assert str(exc) == "tenant_id and idempotency_key are required"
    else:
        raise AssertionError("Expected ValueError")


def test_build_ingestion_rejects_empty_idempotency_key():
    payload = IngestionRequest(**valid_payload())

    try:
        build_ingestion(payload, "tenant-a", "")
    except ValueError as exc:
        assert str(exc) == "tenant_id and idempotency_key are required"
    else:
        raise AssertionError("Expected ValueError")
