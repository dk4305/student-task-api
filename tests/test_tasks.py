# tests/test_tasks.py
# Run tests with:  pytest tests/

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app import app
import models.task as task_model


@pytest.fixture(autouse=True)
def reset_tasks():
    """Clear all tasks before each test so tests don't interfere with each other."""
    task_model.tasks.clear()
    task_model.next_id = 1
    yield


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# ── Home route ──────────────────────────────────────────
def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Task Manager API" in res.data


# ── Create task ─────────────────────────────────────────
def test_create_task(client):
    res = client.post("/api/tasks", json={"title": "Study Flask", "priority": "high"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["task"]["title"] == "Study Flask"
    assert data["task"]["priority"] == "high"
    assert data["task"]["completed"] is False


def test_create_task_missing_title(client):
    res = client.post("/api/tasks", json={"description": "no title here"})
    assert res.status_code == 400


# ── Get all tasks ────────────────────────────────────────
def test_get_all_tasks(client):
    client.post("/api/tasks", json={"title": "Task 1"})
    client.post("/api/tasks", json={"title": "Task 2"})
    res = client.get("/api/tasks")
    assert res.status_code == 200
    assert res.get_json()["count"] == 2


# ── Get single task ──────────────────────────────────────
def test_get_task_by_id(client):
    client.post("/api/tasks", json={"title": "Find me"})
    res = client.get("/api/tasks/1")
    assert res.status_code == 200
    assert res.get_json()["title"] == "Find me"


def test_get_nonexistent_task(client):
    res = client.get("/api/tasks/99")
    assert res.status_code == 404


# ── Update task ──────────────────────────────────────────
def test_update_task(client):
    client.post("/api/tasks", json={"title": "Old title"})
    res = client.put("/api/tasks/1", json={"title": "New title", "completed": True})
    assert res.status_code == 200
    assert res.get_json()["task"]["title"] == "New title"
    assert res.get_json()["task"]["completed"] is True


# ── Delete task ──────────────────────────────────────────
def test_delete_task(client):
    client.post("/api/tasks", json={"title": "Delete me"})
    res = client.delete("/api/tasks/1")
    assert res.status_code == 200
    # Verify it's gone
    assert client.get("/api/tasks/1").status_code == 404


def test_delete_nonexistent_task(client):
    res = client.delete("/api/tasks/99")
    assert res.status_code == 404
