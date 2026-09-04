# Task API

A simple CRUD API to manage a to-do list, built with FastAPI and SQLite.

## How to run

1. Create a virtual environment:
   \`\`\`
   python -m venv venv
   \`\`\`

2. Activate it:
   \`\`\`
   venv\Scripts\Activate.ps1
   \`\`\`

3. Install dependencies:
   \`\`\`
   pip install fastapi uvicorn pydantic
   \`\`\`

4. Run the server:
   \`\`\`
   uvicorn main:app --reload
   \`\`\`

5. Open http://127.0.0.1:8000/docs to see the interactive API docs.

## Database

This project uses **SQLite** because it requires no separate server setup, stores everything in a single file, and is perfect for small projects and learning backend fundamentals.

- Database file: `tasks.db` (created automatically on first run, in the project folder)
- The `tasks` table is created automatically if it doesn't exist
- Three example tasks are inserted only on the first run
- Data now survives server restarts (unlike Assignment 1, which used an in-memory list)

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | / | Root endpoint - API info |
| GET | /health | Check if server is alive |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get one task by ID |
| POST | /tasks | Create a new task |
| PUT | /tasks/{id} | Update an existing task |
| DELETE | /tasks/{id} | Delete a task |

## Example request (curl)

\`\`\`
curl -i -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
\`\`\`

## Example SQL query

\`\`\`sql
SELECT * FROM tasks WHERE done = 1;
\`\`\`

## Swagger UI

Screenshot of the interactive docs at /docs:

![Swagger UI](swagger-screenshot.png)

## Database viewer

Screenshot of the database opened in DB Browser for SQLite:

![Database viewer](db-browser-screenshot.png)