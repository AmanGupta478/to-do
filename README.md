# To-Do App

A small full-stack to-do application built with Flask, SQLite, and a single-page vanilla JavaScript frontend.

## What the Project Does

This app lets you:

- create tasks
- mark tasks as done or active
- delete tasks
- filter the list by `All`, `Active`, and `Done`
- keep tasks persisted in a local SQLite database

The Flask server exposes a JSON API and also serves the frontend from the project root.

## Tech Stack

- Python 3
- Flask
- Flask-CORS
- SQLite
- HTML, CSS, and vanilla JavaScript
- Docker

## Project Structure

```text
to-do/
|-- app.py
|-- index.html
|-- requirements.txt
|-- Dockerfile
|-- todos.db
|-- README.md
```

## How It Works

- `app.py` starts a Flask app on port `5000`
- the root route `/` serves `index.html`
- the API is exposed at `/todos`
- data is stored in `todos.db`
- `init_db()` creates the `todos` table when the app starts
- the frontend calls `http://<current-host>:5000/todos`
- if `index.html` is opened directly from disk, it falls back to `http://127.0.0.1:5000/todos`

## Database Schema

The app creates a single table named `todos`:

```sql
CREATE TABLE IF NOT EXISTS todos (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    title   TEXT    NOT NULL,
    done    INTEGER NOT NULL DEFAULT 0,
    created TEXT    NOT NULL DEFAULT (datetime('now'))
);
```

## Running Locally

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Start the app

```powershell
python app.py
```

The server runs at:

```text
http://127.0.0.1:5000
```

Open that URL in your browser to use the app.

## Running With Docker

Build the image:

```powershell
docker build -t todo-app .
```

Run the container:

```powershell
docker run -p 5000:5000 todo-app
```

Then open:

```text
http://127.0.0.1:5000
```

## API Endpoints

### `GET /`

Returns the frontend page (`index.html`).

### `GET /todos`

Returns all tasks ordered by newest first.

Example response:

```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "done": 0,
    "created": "2026-04-06 06:30:00"
  }
]
```

### `POST /todos`

Creates a new task.

Request body:

```json
{
  "title": "Finish README"
}
```

Returns `201 Created` with the inserted row.

If `title` is missing or blank, the API returns:

```json
{
  "error": "title is required"
}
```

### `PATCH /todos/<id>`

Updates a task's completion state.

- if no body is sent, the route toggles the current `done` value
- you can also send an explicit value

Example request body:

```json
{
  "done": true
}
```

If the task does not exist, the API returns:

```json
{
  "error": "not found"
}
```

### `DELETE /todos/<id>`

Deletes a task by ID.

Example response:

```json
{
  "deleted": 1
}
```

## Frontend Behavior

- loads all tasks on startup
- shows a completion summary like `2 of 5 done`
- supports add via button click or `Enter`
- toggles task completion inline
- deletes tasks inline
- shows filter-specific empty states
- shows an error toast when the API cannot be reached

## Notes

- the app runs Flask in debug mode
- CORS is enabled with `Flask-CORS`
- `todos.db` is created automatically if it does not already exist
- a pre-existing `todos.db` file is currently present in this repository

## Possible Improvements

- edit task titles
- add tests
- add task priorities or due dates
- add search or sorting options
- move configuration such as database path and port into environment variables

## License

No license file is currently included.
