from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """
    Representa una tarea dentro del sistema.
    """
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: str

