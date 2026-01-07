from src.services.task_manager import TaskManager
from typing import Optional

def display_menu() -> None:
    """
    Displays the main menu options to the user.
    """
    print("\n--- To-Do Application Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("------------------------------")

def main() -> None:
    """
    Main function to run the To-Do Application CLI.
    """
    task_manager = TaskManager()
    
    while True:
        display_menu()
        choice: str = input("Enter your choice: ").strip()

        if choice == '6':
            print("Exiting application. Goodbye!")
            break
        elif choice == '1':
            title: str = input("Enter task title: ").strip()
            if not title:
                print("Title cannot be empty. Task not added.")
                continue
            description: str = input("Enter task description (optional): ").strip()
            task = task_manager.add_task(title, description if description else None)
            print(f"Task added: ID {task.id}, Title: '{task.title}'")
        elif choice == '2':
            tasks = task_manager.get_all_tasks()
            if not tasks:
                print("\nNo tasks available.")
            else:
                print("\n--- Your Tasks ---")
                for task_id, task in tasks.items():
                    status: str = "✓ Complete" if task.is_complete else "✗ Incomplete"
                    print(f"ID: {task.id}")
                    print(f"  Title: {task.title}")
                    if task.description:
                        print(f"  Description: {task.description}")
                    print(f"  Status: {status}")
                    print("--------------------")
        elif choice == '3':
            try:
                task_id: int = int(input("Enter the ID of the task to update: ").strip())
            except ValueError:
                print("Invalid Task ID. Please enter a number.")
                continue

            task = task_manager.get_task(task_id)
            if not task:
                print(f"Task with ID {task_id} not found.")
                continue

            print(f"Current Title: '{task.title}'")
            new_title: Optional[str] = input(f"Enter new title (leave blank to keep current): ").strip()
            if not new_title:
                new_title = None # Keep current title

            print(f"Current Description: '{task.description if task.description else ''}'")
            new_description: Optional[str] = input(f"Enter new description (leave blank to keep current): ").strip()
            # An empty string should clear the description, None means keep current
            if new_description == '':
                new_description = '' 
            elif not new_description: # If user just pressed enter
                new_description = None # Keep current description

            try:
                updated_task = task_manager.update_task(task_id, title=new_title, description=new_description)
                if updated_task:
                    print(f"Task ID {task_id} updated successfully.")
                else:
                    print(f"Failed to update task ID {task_id}.") # Should not happen if task found
            except ValueError as e:
                print(f"Error updating task: {e}")
        elif choice == '4':
            try:
                task_id: int = int(input("Enter the ID of the task to delete: ").strip())
            except ValueError:
                print("Invalid Task ID. Please enter a number.")
                continue

            if task_manager.delete_task(task_id):
                print(f"Task ID {task_id} deleted successfully.")
            else:
                print(f"Task with ID {task_id} not found.")
        elif choice == '5':
            try:
                task_id: int = int(input("Enter the ID of the task to toggle status: ").strip())
            except ValueError:
                print("Invalid Task ID. Please enter a number.")
                continue

            updated_task = task_manager.toggle_task_status(task_id)
            if updated_task:
                status: str = "Complete" if updated_task.is_complete else "Incomplete"
                print(f"Task ID {task_id} status toggled to '{status}'.")
            else:
                print(f"Task with ID {task_id} not found.")
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

