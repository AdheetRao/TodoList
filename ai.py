import ollama

def auto_generate_tasks(goal: str):
    """
    Use Llama 3.2 1B to generate subtasks for a given goal.
    Returns a list of dicts with title, description, priority, due_date.
    """
    if not goal.strip():
        return []

    prompt = f"""
    You are a task planner. Break the goal into 3-5 actionable tasks.
    Goal: "{goal}"

    Respond in strict JSON list format:
    [
      {{
        "title": "Task title",
        "description": "Task description",
        "priority": "High|Medium|Low",
        "due_date": ""
      }}
    ]
    """

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": prompt}]
    )

    content = response["message"]["content"]

    import json
    try:
        tasks = json.loads(content)
        if isinstance(tasks, list):
            return tasks
    except Exception:
        # fallback: return one generic task
        return [{
            "title": f"Work on: {goal}",
            "description": "Break this goal into steps and execute.",
            "priority": "Medium",
            "due_date": ""
        }]
    return []

def summarize_backlog(tasks):
    """
    Use Llama 3.2 1B to summarize the backlog of tasks.
    """
    if not tasks:
        return "Backlog is empty."

    text = "Here are the tasks:\n" + "\n".join([t["title"] + " - " + (t.get("description") or "") for t in tasks])
    prompt = f"Summarize the key themes in this task backlog in one short sentence:\n{text}"

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"].strip()
