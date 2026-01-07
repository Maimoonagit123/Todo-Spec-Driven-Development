<!--
---
Sync Impact Report
---
- Version change: 0.0.0 → 1.0.0
- Added sections:
  - Core Principles
  - Key Standards
  - Technology and Tooling Constraints
  - Functional Requirements
  - Project Structure Requirements
  - Process Constraints
  - Success Criteria
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs:
  - TODO(RATIFICATION_DATE): Confirm the original adoption date of this constitution.
-->
# In-Memory Python Todo Console Application (Phase I) Constitution

## Core Principles

### I. Spec-Driven Development
All implementation must originate from approved specifications. No feature implementation without explicit spec approval.

### II. Agentic Workflow Integrity
Development must follow the Agentic Dev Stack workflow:
1. Write specification (`/sp.specify`)
2. Generate implementation plan (`/sp.plan`)
3. Break plan into executable tasks (`/sp.tasks`)
4. Implement using Claude Code (`/sp.implement`)

### III. Correctness and Functional Completeness
All required features must work as specified. The application must meet all functional requirements without deviation.

### IV. Clean Code and Maintainability
Code must be readable, modular, and well-structured. It must follow clean code principles including clear naming, single-responsibility functions, and minimal duplication.

### V. Reproducibility
The project must be capable of being set up and run by a new contributor using only the instructions provided in the `README.md`.

### VI. Zero Manual Coding
All Python source code must be generated via the Claude Code agent. No direct or manual edits to the source code are permitted to ensure full traceability and adherence to the agentic workflow.

## Key Standards

- **Specification Adherence**: All functionality must strictly follow the written specifications.
- **Clear Console I/O**: Console output must be clear, user-friendly, and deterministic.
- **ID-Based Operations**: All task manipulation operations (update, delete, toggle status) must be based on a unique task ID.
- **Status Indicators**: The completion status of tasks must be clearly and visually indicated in all task listings.

## Technology and Tooling Constraints

- **Python Version**: 3.13+
- **Package Management**: UV
- **Development Tools**:
    - Claude Code (mandatory for all code generation)
    - Spec-Kit Plus (mandatory for workflow management)
- **Data Storage**: In-memory only. No file system persistence, databases, or external services are to be used in Phase I.
- **Interface**: Command-Line Interface (CLI) / Console application only.

## Functional Requirements

The application MUST implement the following features:
1.  **Add Task**: Accept a title and description, assign a unique ID, and set the default status to "incomplete".
2.  **View Tasks**: List all tasks, displaying their ID, title, description, and completion status.
3.  **Update Task**: Modify the title and/or description of a task identified by its ID.
4.  **Delete Task**: Remove a task from the list, identified by its ID. Must handle invalid IDs gracefully.
5.  **Mark Complete / Incomplete**: Toggle the completion status of a task identified by its ID.

## Project Structure Requirements

- **Root Directory**: Must contain:
    - `.specify/memory/constitution.md` (this file)
    - `README.md` (with setup and run instructions)
    - `CLAUDE.md` (with Claude Code usage instructions)
- **Specs History**: A `/specs-history` directory must be maintained to contain all versions and iterations of specifications.
- **Source Code**: All Python source code must be located in the `/src` directory and follow a clean, modular structure.

## Process Constraints

- **Workflow**: Development must strictly follow the `Spec → Plan → Tasks → Implement` sequence enforced by Spec-Kit Plus tooling.
- **Traceability**: All iterations must be traceable through the specification history.

## Success Criteria

- All five basic todo features are fully functional as per the requirements.
- The application runs successfully from the console.
- The codebase demonstrably adheres to clean code principles.
- The repository structure matches the defined requirements.
- A clear and unbroken chain of artifacts exists from spec to plan to implementation.
- A new reviewer can successfully clone, set up, and run the application using only the `README.md`.
- There are no violations of the spec-driven or agentic development rules.

## Governance

This Constitution is the single source of truth for project principles and standards. It supersedes all other practices or conventions. Amendments require documentation, review, and a clear migration plan for existing architecture if needed. All development activities, code reviews, and planning sessions must verify compliance with this document.

**Version**: 1.0.0 | **Ratified**: 2026-01-07 | **Last Amended**: 2026-01-07
<!-- TODO(RATIFICATION_DATE): Confirm the original adoption date of this constitution. -->