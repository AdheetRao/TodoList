
import streamlit as st
from db import init_db, add_task, get_tasks, update_task, delete_task
from components import task_editor, new_task_form, ai_generator_form
from ai import auto_generate_tasks, summarize_backlog
from utils import sort_key

st.set_page_config(page_title="To‑Do Manager (CRUD) + AI", page_icon="📝", layout="wide")

# Ensure DB exists
init_db()

st.title("📝 To‑Do Manager")
st.caption("Create, Read, Update, and Delete tasks — with a tiny AI helper for suggestions.")

# Sidebar: Add new task
st.sidebar.header("➕ Add Task")
added, payload = new_task_form()
if added:
    if not payload["title"].strip():
        st.sidebar.error("Title is required.")
    else:
        add_task(**payload)
        st.sidebar.success("Task added!")

# Sidebar: AI Suggestions
st.sidebar.header("✨ AI Helper")
go, goal = ai_generator_form()
if go:
    suggestions = auto_generate_tasks(goal)
    if not suggestions:
        st.sidebar.warning("Please describe a goal.")
    else:
        st.sidebar.write("Suggested subtasks:")
        for i, s in enumerate(suggestions, start=1):
            with st.sidebar.expander(f"{i}. {s['title']}", expanded=False):
                st.write(s["description"])
                c1, c2 = st.columns(2)
                c1.write(f"Priority: **{s['priority']}**")
                if c2.button("Add this task", key=f"suggest_add_{i}"):
                    add_task(s["title"], s["description"], s["priority"], s["due_date"])
                    st.sidebar.success("Added!")

# Main: Filters
st.subheader("Your Tasks")
c1, c2, c3, c4 = st.columns([2,1,1,1])
search = c1.text_input("Search", placeholder="title or description...")
status = c2.selectbox("Status", ["All", "Pending", "In Progress", "Done"])
sort_field = c3.selectbox("Sort by", ["created_at", "priority", "due_date", "title"])
refresh = c4.button("Refresh")

tasks = get_tasks(search=search, status=status)
tasks = sorted(tasks, key=lambda t: sort_key(t, sort_field))

if tasks:
    st.info(summarize_backlog(tasks))
else:
    st.write("No tasks yet. Add one from the left, or use the AI helper!")

for t in tasks:
    with st.expander(f"#{t['id']} — {t['title']}  |  {t['priority']}  |  {t['status']}", expanded=False):
        # Edit form
        saved, edited = task_editor(t, f"edit_form_{t['id']}")
        cols = st.columns(3)
        if saved:
            update_task(
                t["id"],
                title=edited["title"],
                description=edited["description"],
                priority=edited["priority"],
                due_date=edited["due_date"],
                status=edited["status"],
            )
            st.success("Saved changes.")
        if cols[0].button("Mark Done", key=f"done_{t['id']}"):
            update_task(t["id"], status="Done")
            st.success("Marked as Done.")
        if cols[1].button("Mark In Progress", key=f"prog_{t['id']}"):
            update_task(t["id"], status="In Progress")
            st.success("Marked as In Progress.")
        if cols[2].button("🗑️ Delete", key=f"del_{t['id']}"):
            delete_task(t["id"])
            st.error("Deleted task.")
