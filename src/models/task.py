from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Task:
    """
    Represents a single to-do item with an ID, title, description, and completion status.
    """
    id: int
    title: str
    is_complete: bool = False
    description: Optional[str] = None

    def __post_init__(self) -> None:
        """
        Post-initialization hook to perform validation.
        """
        if not self.title:
            raise ValueError("Task title cannot be empty.")
