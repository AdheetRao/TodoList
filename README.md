
# Streamlit To‑Do Manager (CRUD) + Simple AI Suggestions

A clean, scalable Streamlit app demonstrating a full CRUD workflow (Create, Read, Update, Delete)
for tasks using SQLite. Includes a lightweight "AI" helper that suggests subtasks from a goal
without any external APIs (works fully offline).

## Features
- Add, view, update, and delete tasks
- Search, filter by status, sort by priority/dates
- Inline editing per task
- SQLite for persistence (no extra services required)
- Simple AI: auto-generate subtasks from a goal, and a tiny summary of the backlog
- Modular code split across multiple files for clarity and scalability

## Project Structure
```
streamlit_todo_app/
├─ app.py                # Main Streamlit app
├─ db.py                 # Database (SQLite) and CRUD helpers
├─ ai.py                 # Simple "AI" helpers (no external API)
├─ components.py         # UI components
├─ utils.py              # Utility helpers
└─ README.md
```

## Quickstart

1) Create a virtual environment (optional but recommended)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

2) Install dependencies
```bash
pip install streamlit==1.37.0
```

3) Run the app
```bash
streamlit run app.py
```

4) Data persistence
- Tasks are stored in a local SQLite database file: `tasks.db` (created on first run).

## Notes
- The AI helpers are intentionally simple and rule‑based so the app works offline.
- You can replace `ai.py` with calls to your preferred LLM later if desired.
