# Data Model: Task

**Feature**: In-Memory Python Todo Console Application

## Entity: `Task`

Represents a single to-do item in the application.

### Fields

| Field         | Type    | Required | Description                                             | Validation Rules            |
|---------------|---------|----------|---------------------------------------------------------|-----------------------------|
| `id`          | `int`   | Yes      | A unique numeric identifier for the task.               | Must be unique per session. |
| `title`       | `str`   | Yes      | A short, descriptive title for the task.                | Must not be an empty string.|
| `description` | `str`   | No       | An optional, more detailed description of the task.     | None.                       |
| `is_complete` | `bool`  | Yes      | The completion status of the task. Defaults to `False`. | Must be a boolean value.    |

### Relationships

-   None. Each `Task` is a standalone entity.

### State Transitions

A `Task` object has one primary state transition:

-   **Toggling Completion**: The `is_complete` status can be toggled between `False` (incomplete) and `True` (complete) by user action.
