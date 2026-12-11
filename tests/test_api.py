import sqlite3

import pytest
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


@pytest.fixture
def client(tmp_path, monkeypatch):
    database = tmp_path / "test.db"
    setup_database(database)

    monkeypatch.setattr(main, "DATABASE_PATH", str(database))

    return TestClient(main.app)


def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_visitor_counter(client):
    response = client.get("/api/visits")
    assert response.json() == {"visits": 0}

    response = client.post("/api/visits")
    assert response.status_code == 200
    assert response.json() == {"visits": 1}

    response = client.get("/api/visits")
    assert response.json() == {"visits": 1}
