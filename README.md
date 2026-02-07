# Todo CLI Application

A command-line Todo application that stores tasks in memory, implementing add, delete, update, view, and mark complete features.

## Features

- Add new tasks with title and optional description
- View all tasks with status indicators ([ ] for incomplete, [x] for complete)
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- Menu-driven interface with clear prompts
- Input validation and user-friendly error messages

## Requirements

- Python 3.13+

## Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   ```bash
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -e .
   ```

## Usage

Run the application:
```bash
python -m src.main
```

Or alternatively:
```bash
cd src
python main.py
```

The application will present a menu with the following options:
- `add` - Add a new task
- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `mark <id>` - Toggle completion status of a task by ID
- `exit` - Exit the application
- `help` - Show the menu

## Project Structure

```
src/
├── main.py              # Entry point and main application loop
├── models/
│   └── task.py          # Task model and TodoManager
└── cli/
    └── interface.py     # CLI interface and command handling
```

## Architecture

The application follows a clean, modular architecture:
- **Task Model**: Represents individual tasks with id, title, description, and completion status
- **TodoManager**: Handles all task operations (add, update, delete, mark, list)
- **CLI Interface**: Manages user interaction and command processing
- **Main Module**: Orchestrates the application flow

## Development

This project was developed using Spec-Kit Plus following a spec-driven development approach:

1. **Specification**: Defined user stories and requirements
2. **Planning**: Created technical architecture and data models
3. **Tasking**: Broke implementation into granular, testable tasks
4. **Implementation**: Executed tasks following clean code principles

All code follows PEP 8 styling with type hints and comprehensive docstrings."# phase--1-todo" 
