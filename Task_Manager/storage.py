
import json
import os


# Find the JSON file in the project folder
FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "tasks.json"
)


def load_tasks():

    # If the file does not exist, return an empty list
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Task data must be a list.")

        return tasks

    except json.JSONDecodeError as error:
        raise ValueError(
            "Your tasks.json file contains invalid JSON."
        ) from error


def save_tasks(tasks):

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
