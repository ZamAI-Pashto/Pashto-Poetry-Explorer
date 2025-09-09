from fastapi.testclient import TestClient
from app.main import app


def test_create_and_list_poems(tmp_path, monkeypatch):
    # Use a temp sqlite db for test isolation
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/test.db")
    client = TestClient(app)
    # trigger startup to (re)create tables in temp DB
    client.get("/health")
    payload = {
        "title": "ازاد",
        "body": "زړه خبرې دي\nپه اور مې لیکلې",
        "poet_id": None,
        "category_id": None,
    }
    r = client.post("/poems", json=payload)
    assert r.status_code == 201
    poem_id = r.json()["id"]
    r2 = client.get("/poems")
    assert r2.status_code == 200
    assert any(p["id"] == poem_id for p in r2.json())
