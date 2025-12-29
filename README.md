# Task Dependency Management System

This project is a Task Dependency Management System where tasks can depend on other tasks.  
The system prevents circular dependencies, automatically updates task statuses, and provides a simple UI to manage tasks.

---

## Tech Stack

- Backend: Django 4.2 + Django REST Framework
- Frontend: HTML + JavaScript (no external UI libraries)
- Database: SQLite (default Django DB)

---

## Features

- Create tasks
- Add dependencies between tasks
- Detect and prevent circular dependencies
- Auto-update task status when dependencies are completed
- RESTful API design
- Simple frontend consuming backend APIs

