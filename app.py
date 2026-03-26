from flask import Flask
from routes.tasks import tasks_bp

app = Flask(__name__)

# Register blueprints (modular routes)
app.register_blueprint(tasks_bp, url_prefix="/api")


@app.route("/")
def home():
    return {
        "message": "Welcome to the Task Manager API 📝",
        "endpoints": {
            "GET  /api/tasks":        "Get all tasks",
            "GET  /api/tasks/<id>":   "Get a single task",
            "POST /api/tasks":        "Create a new task",
            "PUT  /api/tasks/<id>":   "Update a task",
            "DELETE /api/tasks/<id>": "Delete a task",
        }
    }


if __name__ == "__main__":
    app.run(debug=True)
