# To-Do App

A simple full-stack to-do application with a lightweight Flask API, SQLite storage, and a clean single-page frontend.

## Overview

This project lets you:

- Add new tasks
- Mark tasks as done or active
- Delete tasks
- Filter tasks by `All`, `Active`, and `Done`
- Persist tasks locally with SQLite

The backend API is built with Flask, and the frontend is a standalone `index.html` file that talks to the API over HTTP.

## Tech Stack

- Python
- Flask
- Flask-CORS
- SQLite
- HTML, CSS, and vanilla JavaScript

## Project Structure

```text
to-do/
|-- app.py
|-- index.html
|-- requirements.txt
```

## How It Works

- `app.py` starts a Flask server on `http://127.0.0.1:5000`
- A local SQLite database file named `todos.db` is created automatically when the app starts
- `index.html` sends requests to the API at `http://127.0.0.1:5000/todos`
- CORS is enabled so the frontend can call the backend even if they are opened separately

## Setup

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

### 3. Run the backend

```powershell
python app.py
```

You should see:

```text
Flask To-Do API running at http://127.0.0.1:5000
```

### 4. Open the frontend

Open `index.html` in your browser.

The page will connect to the Flask API running locally on port `5000`.

## API Endpoints

### `GET /todos`

Returns all tasks ordered by newest first.

Example response:

```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "done": 0,
    "created": "2026-04-02 13:25:00"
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

Returns `201 Created` with the new task.

### `PATCH /todos/<id>`

Toggles a task's `done` state by default.

You can also explicitly send a value:

```json
{
  "done": true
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

## Frontend Features

- Styled single-page layout
- Task count summary
- Empty states for different filters
- Click-to-toggle completion
- Click-to-delete tasks
- Inline API error toast if the backend is not running

## Notes

- The database file `todos.db` is not stored in the repository until the app is run
- Flask runs in debug mode in the current version of `app.py`
- The frontend expects the API URL to remain `http://127.0.0.1:5000/todos`

## Future Improvements

- Edit task titles
- Add due dates or priorities
- Add search
- Serve the frontend directly from Flask
- Add tests and a `.gitignore`

## License

No license file is currently included in this project.
