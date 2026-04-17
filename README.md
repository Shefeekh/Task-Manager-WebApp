# Task Manager (Django + REST API)

## 🚀 Features
- User Authentication (Login / Signup / Logout)
- Create, Update, Delete Tasks
- Mark tasks as Completed / Pending
- Search (title + description)
- Filter (All / Pending / Completed)
- Pagination
- REST API with full CRUD
- User-specific task access

## 🛠 Tech Stack
- Python
- Django
- Django REST Framework
- SQLite
- Bootstrap

## 🔌 API Endpoints

| Method | Endpoint | Description |
|-------|--------|------------|
| GET | /api/tasks/ | List tasks |
| POST | /api/tasks/ | Create task |
| GET | /api/tasks/{id}/ | Get single task |
| PUT | /api/tasks/{id}/ | Update task |
| DELETE | /api/tasks/{id}/ | Delete task |

## 🔐 Authentication
- Session-based authentication
- Only logged-in users can access API

## 📌 Key Learnings
- Django CRUD operations
- REST API development
- Serializer usage
- Authentication & permissions
- Query filtering using Q objects
- Clean architecture using ViewSets

## ⚙️ Setup

```bash
git clone <your-repo>
cd task-manager
python -m venv venv
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver