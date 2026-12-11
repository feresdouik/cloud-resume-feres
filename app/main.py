import os
import sqlite3
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    "/opt/cloud-resume-api/visitors.db"
)

app = FastAPI(title="Cloud Resume API")


def get_db():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/visits")
def get_visits():
    with get_db() as db:
        result = db.execute(
            "SELECT COUNT(*) AS total FROM visits"
        ).fetchone()
    return {"visits": result["total"]}


@app.post("/api/visits")
def add_visit():
    with get_db() as db:
        db.execute("INSERT INTO visits DEFAULT VALUES")
        result = db.execute(
            "SELECT COUNT(*) AS total FROM visits"
        ).fetchone()
    return {"visits": result["total"]}
