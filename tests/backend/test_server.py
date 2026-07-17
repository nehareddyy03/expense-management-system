from fastapi.testclient import TestClient
from backend.server import app

client = TestClient(app)


def test_get_expenses():
    response = client.get("/expenses/2024-08-15")

    assert response.status_code == 200


def test_analytics():
    response = client.post("/analytics/",
        json={
            "start_date":"2024-08-01",
            "end_date":"2024-08-31"
        }
    )

    assert response.status_code == 200


def test_monthly_summary():
    response = client.get("/monthly_summary/")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)