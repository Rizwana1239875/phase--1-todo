# Implementation Plan: Todo CLI Application

**Branch**: `001-todo-cli-app` | **Date**: 2026-02-07 | **Spec**: [specs/001-todo-cli-app/spec.md](specs/001-todo-cli-app/spec.md)
**Input**: Feature specification from `/specs/001-todo-cli-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a command-line Todo application in Python with in-memory storage that implements 5 core features: Add, View/List, Update, Delete, and Mark complete/incomplete. The application will follow clean code principles with type hints, docstrings, and modular design as mandated by the project constitution.

## Technical Context

**Language/Version**: Python 3.13+ (as mandated by constitution)
**Primary Dependencies**: UV package manager (as mandated by constitution)
**Storage**: In-memory storage (as specified for basic implementation)
**Testing**: unittest or pytest (recommended by constitution)
**Target Platform**: Console application (cross-platform compatible)
**Project Type**: Single project console application (determines source structure)
**Performance Goals**: Instantaneous response times in console (as mandated by constitution)
**Constraints**: Efficient operations O(1) or O(n), minimal memory overhead (as mandated by constitution)
**Scale/Scope**: Basic todo functionality with add, view, update, delete, mark complete features

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Technology Stack: Compliant - Python 3.13+, UV package manager, no external dependencies
- Code Quality: Compliant - Will implement PEP 8 styling, type hints, docstrings, modular design
- User Experience Consistency: Compliant - Will implement intuitive CLI with clear prompts and status indicators
- Performance Requirements: Compliant - Will aim for O(1) or O(n) operations with instantaneous response
- Development Governance: Compliant - Following spec-driven methodology with reference to constitution
- Project Structure: Compliant - Will use /src for source code
- Non-Functional Guidelines: Compliant - Prioritizing simplicity, readability, and maintainability

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Entry point, console loop, command handling
├── models/              # Data models
│   ├── __init__.py
│   └── task.py          # Task class and TodoManager
├── services/            # Business logic (if needed separately)
│   ├── __init__.py
│   └── todo_service.py  # Todo operations
└── cli/                 # Command-line interface
    ├── __init__.py
    └── interface.py     # CLI interface and input handling

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   └── test_models.py   # Unit tests for models
└── integration/
    ├── __init__.py
    └── test_cli.py      # Integration tests for CLI

# Project root
├── pyproject.toml       # Project metadata and dependencies
├── uv.lock              # Lock file for UV package manager
├── README.md            # Setup and usage instructions
└── .python-version      # Python version specification for UV
```

**Structure Decision**: The structure follows the constitution's requirement for modular design with separate classes for tasks and list management. The CLI interface is separated from the business logic and data models to maintain clean separation of concerns.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Phase 0: Research & Unknown Resolution

### Research Tasks

1. **Data Structure Choice**: Determine optimal in-memory storage approach (list vs dictionary for O(1) lookups)
2. **Input Validation Methods**: Research best practices for validating user input in console applications
3. **Console Display Formatting**: Investigate techniques for clean, readable table-like output in terminal
4. **Python 3.13+ Features**: Identify specific modern Python features to leverage for cleaner code

### Findings Summary

- **Data Structure**: Dictionary with ID as key provides O(1) lookup vs O(n) for list traversal
- **Input Validation**: Using try/except blocks with specific exception handling for robust validation
- **Display Formatting**: f-strings with alignment specifiers for clean tabular output
- **Modern Python**: Using match-case statements (Python 3.10+) for command handling

## Phase 1: Design & Architecture

### Data Model

**Task Entity**:
- id: int (unique identifier, auto-incremented)
- title: str (required, non-empty)
- description: str | None (optional, can be None)
- completed: bool (default False)

**TodoManager**:
- Internal storage: dict[int, Task] for O(1) access by ID
- Methods: add_task(), get_task(), update_task(), delete_task(), mark_task(), list_tasks()
- ID generator: internal counter starting from 1

### Module Design

#### `src/models/task.py`
Contains the Task data class and TodoManager class for handling all task operations.

#### `src/cli/interface.py`
Handles all user interface elements: displaying menus, getting user input, formatting output.

#### `src/main.py`
Entry point of the application, contains the main loop and command routing logic.

### API Contracts

The application will expose a command-line interface with the following commands:
- `add` - Add a new task
- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `mark <id>` - Toggle completion status of a task by ID
- `exit` - Exit the application

## Phase 2: Implementation Approach

### Key Implementation Decisions

1. **Task ID Generation**: Using an internal counter in TodoManager that increments with each new task
2. **Storage Approach**: Dictionary mapping task ID to Task object for O(1) lookup performance
3. **Command Parsing**: Using match-case statement to handle different commands efficiently
4. **Error Handling**: Specific exception handling with user-friendly messages for each operation
5. **Status Toggle**: Single "mark" command that toggles the completed status of a task

### Development Workflow Integration

This plan maps to future tasks as follows:
- Setup and basic structure (models, interfaces)
- Core functionality (add, list)
- Advanced functionality (update, delete, mark)
- Error handling and validation
- Testing and refinement

### Constraints & Assumptions

- **No Persistence**: Data is stored only in memory and will be lost on exit
- **Single User**: Designed for single-user console interaction
- **Terminal Compatibility**: Output formatted for standard terminal width
- **Standard Library Only**: No third-party dependencies beyond Python standard library

### Risks & Mitigations

- **Risk**: Invalid user input causing crashes
  - **Mitigation**: Comprehensive input validation with try/except blocks and user-friendly error messages
- **Risk**: Large number of tasks impacting performance
  - **Mitigation**: Using dictionary for O(1) access and operations
- **Risk**: Memory leaks with extended use
  - **Mitigation**: Proper cleanup and using built-in Python data structures

## Implementation Summary

This plan ensures a clean, maintainable implementation of the Todo CLI application that adheres to the project constitution. The modular design separates concerns appropriately, with clear interfaces between the data models, business logic, and user interface. The use of modern Python features and adherence to PEP 8 standards will result in readable, well-documented code that meets all specified requirements.