# Tasks: In-Memory Python Todo Console Application

**Input**: Design documents from `specs/001-in-memory-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [X] T001 Create a `.gitignore` file with standard Python and `uv` specific patterns.
- [X] T002 Create project directories: `src/models`, `src/services`, `src/cli`, and `tests/unit`.
- [X] T003 [P] Initialize `uv` environment and create an empty `requirements.txt` file.
- [X] T004 [P] Create `__init__.py` files in `src/`, `src/models/`, `src/services/`, and `src/cli/` to define them as Python packages.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data structures and logic that must exist before the UI is built.

- [X] T005 Implement the `Task` data class in `src/models/task.py` as defined in `data-model.md`.
- [X] T006 Implement the `TaskManager` class in `src/services/task_manager.py`. This class will manage an in-memory dictionary of tasks and contain the core logic for adding, retrieving, updating, deleting, and toggling tasks.
- [X] T007 [P] Write unit tests for the `TaskManager` class in `tests/unit/test_task_manager.py`. Ensure all public methods are tested, including edge cases like handling non-existent IDs.

**Checkpoint**: Core logic is implemented and tested. The application is ready for a user interface.

---

## Phase 3: User Story 1 - Core Task Management (Priority: P1) 🎯 MVP

**Goal**: Provide a command-line interface for users to interact with the TaskManager service.

**Independent Test**: The application can be run, and a user can successfully perform all five core task operations (add, view, update, delete, toggle status) through the console menu.

### Implementation for User Story 1

- [X] T008 [US1] Implement the main application loop in `src/cli/main.py` which displays a menu of options to the user.
- [X] T009 [US1] In `src/cli/main.py`, implement the user flow for adding a new task, calling the `TaskManager` service.
- [X] T010 [US1] In `src/cli/main.py`, implement the user flow for viewing all tasks, formatting the output clearly.
- [X] T011 [US1] In `src/cli/main.py`, implement the user flow for updating a task by ID.
- [X] T012 [US1] In `src/cli/main.py`, implement the user flow for deleting a task by ID.
- [X] T013 [US1] In `src/cli/main.py`, implement the user flow for toggling a task's completion status.
- [X] T014 [US1] In `src/cli/main.py`, add robust error handling for invalid user menu choices and incorrect data input.
- [X] T015 [P] [US1] Write integration tests in `tests/unit/test_cli.py` that use `pytest`'s `capsys` or `monkeypatch` fixtures to simulate user input and verify the console output for each feature.

**Checkpoint**: The application is fully functional from the command line.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Finalize documentation and improve code quality.

- [X] T016 [P] Add comprehensive docstrings and type hints to all modules, classes, and functions in the `src/` directory.
- [X] T017 [P] Create a complete `README.md` in the project root, including detailed setup, installation, and execution instructions from `quickstart.md`.

---

## Dependencies & Execution Order

- **Phase 1** must be completed first.
- **Phase 2** depends on Phase 1.
- **Phase 3** depends on Phase 2.
- **Phase 4** can be done in parallel with other phases but is best completed after the core functionality is in place.

Within **Phase 3**, tasks T007-T013 should be completed sequentially as they build upon each other within the same file. T014 can be worked on in parallel once the CLI structure is in place.
