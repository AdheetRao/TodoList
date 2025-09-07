
import streamlit as st

def task_editor(task, form_key: str):
    with st.form(form_key, clear_on_submit=False):
        c1, c2 = st.columns([2, 1])
        title = c1.text_input("Title", task.get("title",""))
        priority = c2.selectbox("Priority", ["High", "Medium", "Low"], index=["High","Medium","Low"].index(task.get("priority","Medium")))
        description = st.text_area("Description", task.get("description",""))
        c3, c4 = st.columns(2)
        due_date = c3.text_input("Due date (YYYY-MM-DD)", task.get("due_date",""))
        status = c4.selectbox("Status", ["Pending", "In Progress", "Done"], index=["Pending","In Progress","Done"].index(task.get("status","Pending")))
        submitted = st.form_submit_button("Save changes", use_container_width=True)
        return submitted, dict(title=title, description=description, priority=priority, due_date=due_date, status=status)

def new_task_form():
    with st.form("add_task_form", clear_on_submit=True):
        title = st.text_input("Title *", placeholder="e.g., Prepare project proposal")
        description = st.text_area("Description", placeholder="Optional details...")
        c1, c2 = st.columns(2)
        priority = c1.selectbox("Priority", ["High", "Medium", "Low"], index=1)
        due_date = c2.text_input("Due date (YYYY-MM-DD)", placeholder="Optional")
        add = st.form_submit_button("Add task", use_container_width=True)
        return add, dict(title=title, description=description, priority=priority, due_date=due_date)

def ai_generator_form():
    with st.form("ai_goal_form", clear_on_submit=True):
        goal = st.text_input("Describe your goal", placeholder="e.g., Launch a personal portfolio website")
        nudge = st.caption("The app will suggest subtasks you can add with one click.")
        go = st.form_submit_button("Generate suggestions", use_container_width=True)
        return go, goal
