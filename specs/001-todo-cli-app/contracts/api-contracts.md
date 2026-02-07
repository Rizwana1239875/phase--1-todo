# API Contracts: Todo CLI Application

**Feature**: Todo CLI Application
**Date**: 2026-02-07
**Branch**: 001-todo-cli-app

## Overview

This document defines the API contracts for the Todo CLI application. Since this is a console application, the "API" refers to the command interface and data contracts.

## Command Interface

### Add Task
- **Command**: `add`
- **Input**: 
  - title (str, required, non-empty)
  - description (str | None, optional)
- **Output**: 
  - Success: Task object with id, title, description, completed
  - Error: Error message string
- **Behavior**: Creates a new task with the given title and optional description. Assigns a unique ID and sets completed status to False.

### List Tasks
- **Command**: `list`
- **Input**: None
- **Output**: 
  - Success: List of Task objects
  - Error: Error message string
- **Behavior**: Returns all tasks in the system with their details.

### Update Task
- **Command**: `update <id>`
- **Input**: 
  - id (int, required, valid task ID)
  - title (str | None, optional)
  - description (str | None, optional)
- **Output**: 
  - Success: Boolean indicating success
  - Error: Error message string
- **Behavior**: Updates the specified task with new values. Preserves existing values if None is provided for a field.

### Delete Task
- **Command**: `delete <id>`
- **Input**: 
  - id (int, required, valid task ID)
- **Output**: 
  - Success: Boolean indicating success
  - Error: Error message string
- **Behavior**: Removes the specified task from the system.

### Mark Task
- **Command**: `mark <id>`
- **Input**: 
  - id (int, required, valid task ID)
- **Output**: 
  - Success: Boolean indicating success
  - Error: Error message string
- **Behavior**: Toggles the completed status of the specified task.

### Exit
- **Command**: `exit`
- **Input**: None
- **Output**: None
- **Behavior**: Exits the application gracefully.

## Data Contracts

### Task Object
```python
{
    "id": int,           # Unique identifier (positive integer)
    "title": str,        # Task title (non-empty string)
    "description": str | None,  # Optional description
    "completed": bool    # Completion status (True/False)
}
```

### Error Response
```python
{
    "error": str         # Error message
}
```

### Success Response
```python
{
    "success": bool,     # Operation success status
    "data": any          # Optional data payload
}
```

## Error Codes

- `INVALID_INPUT`: Provided input does not meet validation requirements
- `TASK_NOT_FOUND`: Requested task ID does not exist
- `EMPTY_TITLE`: Title provided is empty or consists only of whitespace
- `INVALID_ID`: Provided ID is not a valid integer