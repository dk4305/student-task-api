# 📝 Task Manager REST API

A beginner-friendly REST API built with **Python + Flask** for managing tasks.  
This project demonstrates core Web API concepts: CRUD operations, routing, blueprints, and unit testing.

---

## 🚀 Features

- **Create, Read, Update, Delete** tasks via HTTP requests
- Clean project structure using Flask **Blueprints**
- Input **validation** with proper error responses
- **Unit tests** written with `pytest`
- Beginner-friendly, well-commented code

---

## 🛠️ Tech Stack

| Tool       | Purpose                  |
|------------|--------------------------|
| Python 3.x | Core language            |
| Flask      | Web framework / API      |
| pytest     | Unit testing             |

---

## 📁 Project Structure

```
student-task-api/
│
├── app.py               # Entry point — creates and runs the Flask app
├── requirements.txt     # Project dependencies
├── .gitignore
│
├── models/
│   └── task.py          # Data model + in-memory storage logic
│
├── routes/
│   └── tasks.py         # All API route handlers (Blueprint)
│
└── tests/
    └── test_tasks.py    # Unit tests for all endpoints
```

---

## ⚙️ Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/student-task-api.git
cd student-task-api
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
python app.py
```

The API will be available at: `http://127.0.0.1:5000`

---

## 📡 API Endpoints

| Method   | Endpoint            | Description          |
|----------|---------------------|----------------------|
| `GET`    | `/api/tasks`        | Get all tasks        |
| `GET`    | `/api/tasks/<id>`   | Get a task by ID     |
| `POST`   | `/api/tasks`        | Create a new task    |
| `PUT`    | `/api/tasks/<id>`   | Update a task        |
| `DELETE` | `/api/tasks/<id>`   | Delete a task        |

---

## 🧪 Example Requests

**Create a task:**
```bash
curl -X POST http://127.0.0.1:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Study Flask", "description": "Learn routing and blueprints", "priority": "high"}'
```

**Get all tasks:**
```bash
curl http://127.0.0.1:5000/api/tasks
```

**Update a task:**
```bash
curl -X PUT http://127.0.0.1:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

**Delete a task:**
```bash
curl -X DELETE http://127.0.0.1:5000/api/tasks/1
```

---

## 🧪 Running Tests

```bash
pytest tests/
```

---

## 🌱 Future Improvements (Ideas to extend this project)

- [ ] Add a real database using **SQLite + SQLAlchemy**
- [ ] Add **due dates** to tasks
- [ ] Add **user authentication** (JWT tokens)
- [ ] Build a simple frontend with HTML/CSS/JS
- [ ] Deploy to **Render** or **Railway** (free hosting)

---

## 👨‍💻 Author

**Your Name**  
TE IT Engineering Student  
[GitHub](https://github.com/YOUR_USERNAME) • [LinkedIn](https://linkedin.com/in/YOUR_USERNAME)
