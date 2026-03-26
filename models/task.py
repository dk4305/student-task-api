# models/task.py
# This acts as our "database" for now (stored in memory)
# In a real project, you'd use SQLite or PostgreSQL instead.

tasks = []         # List to store all tasks
next_id = 1        # Auto-incrementing ID counter


def get_all_tasks():
    """Return all tasks."""
    return tasks


def get_task_by_id(task_id):
    """Find and return a task by its ID, or None if not found."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def create_task(title, description="", priority="medium"):
    """Create a new task and add it to the list."""
    global next_id
    task = {
        "id": next_id,
        "title": title,
        "description": description,
        "priority": priority,     # low / medium / high
        "completed": False
    }
    tasks.append(task)
    next_id += 1
    return task


def update_task(task_id, data):
    """Update fields of an existing task. Returns updated task or None."""
    task = get_task_by_id(task_id)
    if not task:
        return None
    # Only update fields that are provided in the request
    task["title"]       = data.get("title",       task["title"])
    task["description"] = data.get("description", task["description"])
    task["priority"]    = data.get("priority",    task["priority"])
    task["completed"]   = data.get("completed",   task["completed"])
    return task


def delete_task(task_id):
    """Delete a task by ID. Returns True if deleted, False if not found."""
    global tasks
    original_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    return len(tasks) < original_len
