Built as part of my backend development learning to understand real-world API design and user-based data handling.


💠 Task Manager Web Application (Django + DRF)

A full-stack task management web application built using Django and Django REST Framework.

This application allows users to manage tasks with full CRUD functionality, search and filter tasks, and interact with the system through both a web interface and REST API.

---

💠 🔍 Key Features

- User Authentication (Signup, Login, Logout)
- Task CRUD Operations (Create, Update, Delete)
- Mark tasks as Completed / Pending
- Search functionality (Title + Description)
- Filter tasks (All / Pending / Completed)
- Pagination for task lists
- REST API using Django REST Framework
- User-specific data isolation (each user sees only their tasks)

---

💠 ⚙️ Backend Architecture

- Built using Django MVC pattern
- REST API implemented using ViewSets
- Serializer layer used for model-to-JSON conversion
- Query filtering using Django ORM and Q objects
- Authentication enforced using permission classes

---

💠 🧠 What I Learned

- Designing and building REST APIs
- Handling user authentication and permissions
- Structuring Django applications for scalability
- Using ViewSets to simplify API logic
- Debugging real-world backend issues

---

💠 📸 Screenshots

### Home
![Dashboard](screenshots/Overall-view.png)

### Task List
![Task List](screenshots/task-list.png)

### Login Page
![Login](screenshots/login-page.png)

### API View
![API](screenshots/api-view.png)

### Add Task 
![Add Task](screenshots/add-task.png)

---

💠 🔌 API Overview

The application exposes RESTful endpoints for task management:

- `GET /api/tasks/` → Retrieve all tasks
- `POST /api/tasks/` → Create new task
- `GET /api/tasks/{id}/` → Retrieve task details
- `PUT /api/tasks/{id}/` → Update task
- `DELETE /api/tasks/{id}/` → Delete task

All endpoints are protected and require authentication.