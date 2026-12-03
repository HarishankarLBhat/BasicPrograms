
from datetime import datetime
from uuid import uuid4


def create_task(name, category, date_text, time_text):

    # Validate task name
    name = name.strip()

    if not name:
        raise ValueError("Task name cannot be empty.")

    # Combine date and time
    try:
        deadline = datetime.strptime(
            date_text + " " + time_text,
            "%Y-%m-%d %H:%M"
        )
    except ValueError:
        raise ValueError(
            "Invalid date or time. Use HH:MM format."
        )

    # Create task dictionary
    task = {
        "id": str(uuid4()),
        "task": name,
        "category": category,
        "deadline": deadline.isoformat(timespec="minutes"),
        "completed": False
    }

    return task


def sort_tasks(tasks):

    return sorted(
        tasks,
        key=lambda item: datetime.fromisoformat(
            item["deadline"]
        )
    )


def update_task(tasks, task_id, name, category, date_text, time_text):

    new_task = create_task(
        name,
        category,
        date_text,
        time_text
    )

    for task in tasks:

        if task["id"] == task_id:

            task["task"] = new_task["task"]
            task["category"] = new_task["category"]
            task["deadline"] = new_task["deadline"]

            return

    raise ValueError("Task not found.")


def delete_task(tasks, task_id):

    for task in tasks:

        if task["id"] == task_id:
            tasks.remove(task)
            return

    raise ValueError("Task not found.")


def toggle_completion(tasks, task_id):

    for task in tasks:

        if task["id"] == task_id:

            task["completed"] = not task["completed"]
            return

    raise ValueError("Task not found.")


def get_tasks_for_view(tasks, view):

    now = datetime.now()

    if view == "Completed":

        filtered = [
            task for task in tasks
            if task["completed"]
        ]

    elif view == "Overdue":

        filtered = [
            task for task in tasks
            if not task["completed"]
            and datetime.fromisoformat(task["deadline"]) < now
        ]

    elif view == "Upcoming":

        filtered = [
            task for task in tasks
            if not task["completed"]
            and datetime.fromisoformat(task["deadline"]) >= now
        ]

    elif view == "Dashboard":

        filtered = [
            task for task in tasks
            if not task["completed"]
        ]

    else:
        filtered = tasks.copy()

    return sort_tasks(filtered)
