import json
from models.task import Task

FILE_PATH = "tasks.json"

def load_tasks() -> list[Task]:
    """
    Carga las tareas desde un archivo JSON.
    """
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)
            return [Task(**item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_tasks(tasks: list[Task]) -> None:
    """
    Guarda las tareas en un archivo JSON.
    """
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(
            [task.__dict__ for task in tasks],
            file,
            indent=4,
            ensure_ascii=False
        )

