from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    assert "Chess Club" in response.json()


def test_signup_twice_is_rejected():
    email = "test@mergington.edu"
    first = client.post(f"/activities/Art Club/signup?email={email}")
    assert first.status_code == 200
    second = client.post(f"/activities/Art Club/signup?email={email}")
    assert second.status_code == 400
