from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_robots_needing_charging():
    response = client.get("/robots?needs_charging=true")
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["name"] == "Вега"
    assert data[0]["battery"] <= 20