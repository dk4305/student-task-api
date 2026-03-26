# routes/tasks.py
# All API routes related to tasks are defined here.
# Blueprint keeps routes organized and separate from app.py.

from flask import Blueprint, request, jsonify
from models.task import (
    get_all_tasks, get_task_by_id,
    create_task, update_task, delete_task
)

tasks_bp = Blueprint("tasks", __name__)


# ─────────────────────────────────────────────
# GET /api/tasks  →  Fetch all tasks
# ─────────────────────────────────────────────
@tasks_bp.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify({"tasks": get_all_tasks(), "count": len(get_all_tasks())}), 200


# ─────────────────────────────────────────────
# GET /api/tasks/<id>  →  Fetch one task
# ─────────────────────────────────────────────
@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = get_task_by_id(task_id)
    if not task:
        return jsonify({"error": f"Task with id {task_id} not found"}), 404
    return jsonify(task), 200


# ─────────────────────────────────────────────
# POST /api/tasks  →  Create a new task
# Body: { "title": "...", "description": "...", "priority": "high" }
# ─────────────────────────────────────────────
@tasks_bp.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    # Validate: title is required
    if not data or not data.get("title"):
        return jsonify({"error": "Field 'title' is required"}), 400

    task = create_task(
        title=data["title"],
        description=data.get("description", ""),
        priority=data.get("priority", "medium")
    )
    return jsonify({"message": "Task created!", "task": task}), 201


# ─────────────────────────────────────────────
# PUT /api/tasks/<id>  →  Update a task
# ─────────────────────────────────────────────
@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def modify_task(task_id):
    data = request.get_json()
    task = update_task(task_id, data)
    if not task:
        return jsonify({"error": f"Task with id {task_id} not found"}), 404
    return jsonify({"message": "Task updated!", "task": task}), 200


# ─────────────────────────────────────────────
# DELETE /api/tasks/<id>  →  Delete a task
# ─────────────────────────────────────────────
@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):
    deleted = delete_task(task_id)
    if not deleted:
        return jsonify({"error": f"Task with id {task_id} not found"}), 404
    return jsonify({"message": f"Task {task_id} deleted successfully"}), 200
