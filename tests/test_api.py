import sqlite3

from fastapi.testclient import TestClient

from app import main


def setup_database(path):
    with sqlite3.connect(path) as db:
        db.execute("""
            CREATE TABLE visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                visited_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def test_api(tmp_path, monkeypatch):
    database = tmp_path / "test.db"
    setup_database(database)

    monkeypatch.setattr(main, "DATABASE_PATH", str(database))

    client = TestClient(main.app)

    assert client.get("/api/health").json() == {"status": "ok"}
    assert client.get("/api/visits").json() == {"visits": 0}

    response = client.post("/api/visits")
    assert response.status_code == 200
    assert response.json() == {"visits": 1}

    assert client.get("/api/visits").json() == {"visits": 1}
