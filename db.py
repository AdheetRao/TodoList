
import sqlite3
from typing import List, Dict, Any, Optional
from contextlib import closing
from utils import now_iso, normalize_priority

DB_PATH = "tasks.db"

def _connect():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    with closing(_connect()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT DEFAULT 'Medium',
                due_date TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """
        )

def add_task(title: str, description: str = "", priority: str = "Medium",
             due_date: Optional[str] = None) -> int:
    priority = normalize_priority(priority)
    now = now_iso()
    with closing(_connect()) as conn, conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, description, priority, due_date, status, created_at, updated_at) VALUES (?, ?, ?, ?, 'Pending', ?, ?)",
            (title.strip(), description.strip(), priority, (due_date or "").strip(), now, now)
        )
        return cur.lastrowid

def get_tasks(search: str = "", status: Optional[str] = None) -> List[Dict[str, Any]]:
    q = "SELECT id, title, description, priority, due_date, status, created_at, updated_at FROM tasks"
    args = []
    clauses = []
    if search:
        clauses.append("(title LIKE ? OR description LIKE ?)")
        args.extend([f"%{search}%", f"%{search}%"])
    if status and status != "All":
        clauses.append("status = ?")
        args.append(status)
    if clauses:
        q += " WHERE " + " AND ".join(clauses)
    q += " ORDER BY created_at DESC"
    with closing(_connect()) as conn:
        cur = conn.execute(q, args)
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]

def update_task(task_id: int, *, title: Optional[str]=None, description: Optional[str]=None,
                priority: Optional[str]=None, due_date: Optional[str]=None, status: Optional[str]=None) -> None:
    fields = []
    args = []
    if title is not None:
        fields.append("title = ?")
        args.append(title.strip())
    if description is not None:
        fields.append("description = ?")
        args.append(description.strip())
    if priority is not None:
        fields.append("priority = ?")
        args.append(normalize_priority(priority))
    if due_date is not None:
        fields.append("due_date = ?")
        args.append((due_date or "").strip())
    if status is not None:
        fields.append("status = ?")
        args.append(status)
    fields.append("updated_at = ?")
    from utils import now_iso
    args.append(now_iso())
    args.append(task_id)
    with closing(_connect()) as conn, conn:
        conn.execute(f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?", args)

def delete_task(task_id: int) -> None:
    with closing(_connect()) as conn, conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
