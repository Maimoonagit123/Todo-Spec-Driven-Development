# In-Memory Python Todo Console Application

This is a simple command-line interface (CLI) To-Do application developed using Python. It operates entirely in memory, meaning all tasks are lost when the application is closed. This project serves as a demonstration of spec-driven development and agentic workflows.

## Features

-   Add new tasks with a title and optional description.
-   View all existing tasks with their ID, title, description, and status.
-   Update the title and/or description of an existing task.
-   Delete tasks by their ID.
-   Toggle the completion status of tasks.

## Quickstart Guide

This guide provides the steps to set up and run the application locally.

### Prerequisites

-   Python 3.13+
-   `uv` package manager (`pip install uv`)

### Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment**:
    ```bash
    uv venv
    ```

3.  **Activate the virtual environment**:
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install dependencies** (if any are added in the future):
    ```bash
    uv pip install -r requirements.txt
    ```

### Running the Application

Once the setup is complete, you can run the application from the root of the project directory:

```bash
.venv\Scripts\python.exe -m src.cli.main
```

This will start the interactive console menu where you can manage your to-do list.

## Project Structure

```
.
├── .gemini/
├── .git/
├── .specify/
├── src/
│   ├── cli/
│   │   └── main.py       # Main application entry point and CLI logic
│   │   └── __init__.py
│   ├── models/
│   │   └── task.py       # Data model for a single Task
│   │   └── __init__.py
│   └── services/
│       └── task_manager.py # Manages in-memory collection of tasks
│       └── __init__.py
├── tests/
│   └── unit/
│       ├── test_cli.py       # Integration tests for CLI interactions
│       └── test_task_manager.py # Unit tests for TaskManager logic
├── specs/
│   └── 001-in-memory-todo-app/
│       ├── checklists/
│       │   └── requirements.md
│       ├── data-model.md
│       ├── plan.md
│       ├── quickstart.md
│       ├── research.md
│       ├── spec.md
│       └── tasks.md
├── history/
│   └── prompts/
├── .gitignore
├── GEMINI.md
└── README.md
└── requirements.txt
```
