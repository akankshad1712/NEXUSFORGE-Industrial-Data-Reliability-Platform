from fastapi.testclient import TestClient

from nexusforge.main import app


def test_health_live():
    response = TestClient(app).get("/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "alive"
