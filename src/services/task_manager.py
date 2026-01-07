from typing import Dict, Optional
from src.models.task import Task

class TaskManager:
    """
    Manages a collection of tasks in memory. This class is implemented as a singleton.
    """
    _instance: Optional['TaskManager'] = None
    _next_id: int = 1

    def __new__(cls) -> 'TaskManager':
        """
        Ensures only one instance of TaskManager exists (singleton pattern).
        """
        if cls._instance is None:
            cls._instance = super(TaskManager, cls).__new__(cls)
            cls._instance.tasks: Dict[int, Task] = {}
            cls._instance._next_id = 1  # Reset for testing/new instance purposes
        return cls._instance

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Adds a new task to the manager.

        Args:
            title (str): The title of the task.
            description (Optional[str]): An optional description for the task.

        Returns:
            Task: The newly created task object.
        """
        task_id = self._next_id
        self._next_id += 1
        task = Task(id=task_id, title=title, description=description)
        self.tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve.

        Returns:
            Optional[Task]: The task object if found, otherwise None.
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> Dict[int, Task]:
        """
        Retrieves all tasks currently managed.

        Returns:
            Dict[int, Task]: A dictionary of all tasks, keyed by their IDs.
        """
        return self.tasks

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Updates an existing task's title and/or description.

        Args:
            task_id (int): The ID of the task to update.
            title (Optional[str]): The new title for the task. If None, the title is not changed.
            description (Optional[str]): The new description for the task. If None, the description is not changed.
                                         An empty string will clear the description.

        Returns:
            Optional[Task]: The updated task object if found, otherwise None.

        Raises:
            ValueError: If an attempt is made to update the title to an empty string.
        """
        task = self.tasks.get(task_id)
        if task:
            if title is not None:
                if not title:
                    raise ValueError("Task title cannot be empty.")
                task.title = title
            if description is not None:
                task.description = description
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.

        Args:
            task_id (int): The ID of the task to delete.

        Returns:
            bool: True if the task was deleted, False otherwise.
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggles the completion status of a task.

        Args:
            task_id (int): The ID of the task whose status is to be toggled.

        Returns:
            Optional[Task]: The updated task object if found, otherwise None.
        """
        task = self.tasks.get(task_id)
        if task:
            task.is_complete = not task.is_complete
            return task
        return None
