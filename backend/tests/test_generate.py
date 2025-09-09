from fastapi.testclient import TestClient
from app.main import app


def test_generate_simple():
    client = TestClient(app)
    r = client.post("/generate", json={"theme": "love", "genre": "غزل", "lines": 4})
    assert r.status_code == 200
    data = r.json()
    assert "title" in data and "body" in data
    assert len(data["body"].splitlines()) == 4
