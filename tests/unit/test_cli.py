import pytest
from unittest.mock import patch
from io import StringIO
from src.cli.main import main
from src.services.task_manager import TaskManager # Import to reset instance if needed

@pytest.fixture
def clean_task_manager():
    # Ensure a clean singleton instance for each test
    TaskManager._instance = None
    return TaskManager()

def simulate_input(monkeypatch, inputs):
    """Helper to simulate user input."""
    input_generator = (i for i in inputs)
    monkeypatch.setattr('builtins.input', lambda prompt: next(input_generator))

def get_output(capsys):
    """Helper to get captured stdout and stderr."""
    out, err = capsys.readouterr()
    return out.strip(), err.strip()

def test_add_task_and_view(monkeypatch, capsys, clean_task_manager):
    # Simulate user adding a task and then viewing it
    simulate_input(monkeypatch, [
        '1', 'Test Task 1', 'Description 1', # Add task
        '2', # View tasks
        '6'  # Exit
    ])
    main()
    out, err = get_output(capsys)

    assert "Task added: ID 1, Title: 'Test Task 1'" in out
    assert "--- Your Tasks ---" in out
    assert "ID: 1" in out
    assert "Title: Test Task 1" in out
    assert "Description: Description 1" in out
    assert "Status: ✗ Incomplete" in out
    assert "Exiting application. Goodbye!" in out

def test_add_task_empty_title(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        '1', '', # Add task with empty title
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Title cannot be empty. Task not added." in out
    assert "Task added:" not in out

def test_update_task(monkeypatch, capsys, clean_task_manager):
    # Add a task
    clean_task_manager.add_task("Initial Title", "Initial Description")

    # Simulate user updating the task
    simulate_input(monkeypatch, [
        '3', '1', # Update task with ID 1
        'Updated Title', 'Updated Description', # New title and description
        '2', # View tasks
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)

    assert "Task ID 1 updated successfully." in out
    assert "Title: Updated Title" in out
    assert "Description: Updated Description" in out

def test_update_task_non_existent(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        '3', '999', # Update non-existent task
        'New Title', 'New Desc',
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Task with ID 999 not found." in out

def test_delete_task(monkeypatch, capsys, clean_task_manager):
    clean_task_manager.add_task("Task to delete")
    simulate_input(monkeypatch, [
        '4', '1', # Delete task ID 1
        '2', # View tasks (should be empty)
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Task ID 1 deleted successfully." in out
    assert "No tasks available." in out

def test_delete_task_non_existent(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        '4', '999', # Delete non-existent
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Task with ID 999 not found." in out

def test_toggle_task_status(monkeypatch, capsys, clean_task_manager):
    clean_task_manager.add_task("Toggle me") # ID 1
    simulate_input(monkeypatch, [
        '5', '1', # Toggle status for ID 1 (incomplete -> complete)
        '2', # View tasks
        '5', '1', # Toggle status for ID 1 (complete -> incomplete)
        '2', # View tasks
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)

    assert "Task ID 1 status toggled to 'Complete'." in out
    assert "Status: ✓ Complete" in out
    assert "Task ID 1 status toggled to 'Incomplete'." in out
    assert "Status: ✗ Incomplete" in out

def test_toggle_task_status_non_existent(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        '5', '999', # Toggle non-existent
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Task with ID 999 not found." in out

def test_invalid_menu_choice(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        'invalid', # Invalid choice
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Invalid choice. Please try again." in out

def test_invalid_task_id_input(monkeypatch, capsys, clean_task_manager):
    simulate_input(monkeypatch, [
        '3', 'abc', # Update, then invalid ID
        '6' # Exit
    ])
    main()
    out, err = get_output(capsys)
    assert "Invalid Task ID. Please enter a number." in out

