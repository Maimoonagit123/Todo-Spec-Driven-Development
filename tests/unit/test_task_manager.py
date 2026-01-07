import pytest
from src.models.task import Task
from src.services.task_manager import TaskManager

@pytest.fixture
def task_manager():
    # Reset the singleton instance for each test
    TaskManager._instance = None
    return TaskManager()

def test_add_task(task_manager):
    task = task_manager.add_task("Buy groceries", "Milk, Eggs, Bread")
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, Eggs, Bread"
    assert not task.is_complete
    assert task_manager.get_task(1) == task

def test_add_multiple_tasks(task_manager):
    task1 = task_manager.add_task("Task One")
    task2 = task_manager.add_task("Task Two")
    assert task1.id == 1
    assert task2.id == 2
    assert len(task_manager.get_all_tasks()) == 2

def test_get_task(task_manager):
    task = task_manager.add_task("Test Task")
    retrieved_task = task_manager.get_task(task.id)
    assert retrieved_task == task
    assert task_manager.get_task(999) is None

def test_get_all_tasks(task_manager):
    assert len(task_manager.get_all_tasks()) == 0
    task1 = task_manager.add_task("Task One")
    task2 = task_manager.add_task("Task Two")
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 2
    assert all_tasks[task1.id] == task1
    assert all_tasks[task2.id] == task2

def test_update_task(task_manager):
    task = task_manager.add_task("Old Title", "Old Description")
    updated_task = task_manager.update_task(task.id, title="New Title", description="New Description")
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert task_manager.get_task(task.id).title == "New Title"
    assert task_manager.get_task(task.id).description == "New Description"

def test_update_task_partial(task_manager):
    task = task_manager.add_task("Title", "Description")
    updated_task = task_manager.update_task(task.id, title="New Title Only")
    assert updated_task.title == "New Title Only"
    assert updated_task.description == "Description" # Description should remain unchanged

def test_update_task_non_existent(task_manager):
    updated_task = task_manager.update_task(999, title="Non Existent")
    assert updated_task is None

def test_update_task_empty_title_raises_error(task_manager):
    task = task_manager.add_task("Valid Title")
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        task_manager.update_task(task.id, title="")

def test_delete_task(task_manager):
    task = task_manager.add_task("Task to delete")
    assert task_manager.delete_task(task.id)
    assert task_manager.get_task(task.id) is None
    assert len(task_manager.get_all_tasks()) == 0

def test_delete_task_non_existent(task_manager):
    assert not task_manager.delete_task(999)

def test_toggle_task_status(task_manager):
    task = task_manager.add_task("Toggle me")
    assert not task.is_complete
    
    toggled_task = task_manager.toggle_task_status(task.id)
    assert toggled_task.is_complete
    assert task_manager.get_task(task.id).is_complete

    toggled_task = task_manager.toggle_task_status(task.id)
    assert not toggled_task.is_complete
    assert not task_manager.get_task(task.id).is_complete

def test_toggle_task_status_non_existent(task_manager):
    toggled_task = task_manager.toggle_task_status(999)
    assert toggled_task is None

def test_task_model_empty_title_raises_error():
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        Task(id=1, title="")

