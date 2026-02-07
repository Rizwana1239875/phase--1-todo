# Data Model: Todo CLI Application

**Feature**: Todo CLI Application
**Date**: 2026-02-07
**Branch**: 001-todo-cli-app

## Overview

This document defines the data model for the Todo CLI application, including the core entities, their attributes, relationships, and validation rules.

## Core Entities

### Task

The Task entity represents a single todo item in the application.

**Attributes**:
- `id`: int (required, unique, auto-generated)
  - Unique identifier for the task
  - Auto-incremented starting from 1
  - Used as the key in the storage dictionary
- `title`: str (required, non-empty)
  - The title or name of the task
  - Must be a non-empty string
  - Minimum length: 1 character
- `description`: str | None (optional)
  - Optional detailed description of the task
  - Can be None if no description is provided
  - Maximum recommended length: 200 characters
- `completed`: bool (required, default: False)
  - Indicates whether the task is completed
  - True if completed, False if incomplete
  - Default value is False when creating a new task

**Validation Rules**:
- `id` must be a positive integer
- `title` must be a non-empty string (length > 0)
- `title` must not consist only of whitespace characters
- `completed` must be a boolean value
- `description` can be None or a string

**State Transitions**:
- `completed` can transition from False to True (mark complete)
- `completed` can transition from True to False (mark incomplete)

### TodoManager

The TodoManager entity manages the collection of tasks and provides operations for manipulating them.

**Attributes**:
- `_tasks`: dict[int, Task] (private)
  - Internal storage of tasks indexed by ID
  - Keys are task IDs, values are Task objects
- `_next_id`: int (private)
  - Tracks the next available ID for new tasks
  - Starts at 1 and increments with each new task

**Operations**:
- `add_task(title: str, description: str | None) -> int`
  - Creates a new task with the given title and optional description
  - Assigns the next available ID
  - Sets completed status to False by default
  - Returns the ID of the newly created task
- `get_task(task_id: int) -> Task | None`
  - Retrieves a task by its ID
  - Returns None if the task doesn't exist
- `update_task(task_id: int, title: str | None, description: str | None) -> bool`
  - Updates the title and/or description of a task
  - Preserves existing values if None is passed for a field
  - Returns True if successful, False if task doesn't exist
- `delete_task(task_id: int) -> bool`
  - Removes a task by its ID
  - Returns True if successful, False if task doesn't exist
- `mark_task(task_id: int) -> bool`
  - Toggles the completed status of a task
  - Returns True if successful, False if task doesn't exist
- `list_tasks() -> list[Task]`
  - Returns a list of all tasks sorted by ID
  - Returns an empty list if no tasks exist

## Relationships

- TodoManager contains zero-to-many Task entities
- Each Task belongs to exactly one TodoManager instance

## Constraints

- Task IDs must be unique within a single TodoManager instance
- Task titles must not be empty or consist only of whitespace
- Task IDs are auto-generated and sequential starting from 1
- Deleted task IDs are not reused (to prevent confusion)