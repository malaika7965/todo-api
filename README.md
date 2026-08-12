# Task API

A simple CRUD API to manage a to-do list, built with FastAPI.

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

## Swagger UI

Screenshot of the interactive docs at /docs:

![Swagger UI](swagger-screenshot.png)