from models.task import Task
from utils.date_utils import get_current_datetime

def create_task(tasks: list, title: str, description: str | None) -> Task:
    if not title or title.strip() == "":
        raise ValueError("El título no puede estar vacío")

    new_id = tasks[-1].id + 1 if tasks else 1

    task = Task(
        id=new_id,
        title=title.strip(),
        description=description.strip() if description else None,
        completed=False,
        created_at=get_current_datetime()
    )

    tasks.append(task)
    return task


def list_tasks(tasks: list) -> None:
    if not tasks:
        print("No hay tareas registradas.")
        return

    print("\nID | Estado | Título")
    print("-------------------------")
    for task in tasks:
        status = "✔" if task.completed else "✘"
        print(f"{task.id:<2} |  {status}    | {task.title}")


def update_task(tasks: list, task_id: int, completed: bool | None = None,
                title: str | None = None, description: str | None = None) -> None:
    task = next((t for t in tasks if t.id == task_id), None)

    if not task:
        raise ValueError("Tarea no encontrada")

    if completed is not None:
        task.completed = completed
    if title:
        task.title = title.strip()
    if description is not None:
        task.description = description.strip()


def delete_task(tasks: list, task_id: int) -> None:
    task = next((t for t in tasks if t.id == task_id), None)

    if not task:
        raise ValueError("Tarea no encontrada")

    tasks.remove(task)

