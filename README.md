![Task Tracker API](assets/task-tracker-banner.png)

# Task Tracker API

A simple REST API for managing tasks, built with FastAPI and SQLAlchemy.

## Features

- Create new tasks
- Retrieve all tasks
- Retrieve a task by its ID
- Update existing tasks
- Delete tasks
- Search tasks by title
- Set task priority (1–5)
- Track task completion status

## Tech Stack

- **Python** — programming language
- **FastAPI** — web framework
- **SQLAlchemy** — ORM for database operations
- **SQLite** — database
- **Pydantic** — data validation
- **Uvicorn** — ASGI server

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Meltisq/Study-fastapi-project.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Study-fastapi-project
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API Documentation

Interactive API documentation is available through Swagger UI:

`http://127.0.0.1:8000/docs`

## Project Status

Project development is complete. The main functionality has been implemented and tested.