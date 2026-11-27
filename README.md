# Task Management API

A simple RESTful Task Management API built with **Python** and **FastAPI**.

## Features

- Create new tasks.
- Retrieve all tasks.
- Update existing tasks.
- Delete tasks.
- Validate input data using Pydantic.
- Handle errors using HTTP status codes.
- Store tasks in an in-memory dictionary.

## Project Structure

```text
task-management-api/
└── task_manager/
    ├── main.py
    ├── schemas.py
    └── models.py
```

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Dataclasses

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd task-management-api/task_manager
```

3. Install the dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the server, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Data Storage

Tasks are stored in an in-memory dictionary. Data is reset when the application restarts.

---

**Developed as a Python FastAPI Task Management API assignment.**

![Uploading image.png…]()
![Uploading image.png…]()
![Uploading image.png…]()
![Uploading image.png…]()

