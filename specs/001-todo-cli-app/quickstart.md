# Quickstart Guide: Todo CLI Application

**Feature**: Todo CLI Application
**Date**: 2026-02-07
**Branch**: 001-todo-cli-app

## Overview

This guide provides instructions for quickly setting up and running the Todo CLI application.

## Prerequisites

- Python 3.13+ installed on your system
- UV package manager installed

## Setup

1. Clone or navigate to the project directory
2. Create a virtual environment using UV:
   ```bash
   uv venv
   ```
3. Activate the virtual environment:
   - On Windows: `source .venv/Scripts/activate`
   - On macOS/Linux: `source .venv/bin/activate`
4. Install dependencies (if any are added later):
   ```bash
   uv pip sync requirements.txt
   ```

## Running the Application

To run the Todo CLI application:

```bash
python src/main.py
```

## Using the Application

Once the application is running, you'll see a menu with the following options:

- `add` - Add a new task
- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `mark <id>` - Toggle completion status of a task by ID
- `exit` - Exit the application

### Example Usage

1. **Add a task**:
   ```
   > add
   Enter title: Buy groceries
   Enter description (optional): Need to buy milk, bread, eggs
   ```

2. **List all tasks**:
   ```
   > list
   ID  Title            Description              Status
   1   Buy groceries    Need to buy milk...      [ ]
   ```

3. **Mark a task complete**:
   ```
   > mark 1
   Task 1 marked as complete.
   ```

4. **Update a task**:
   ```
   > update 1
   Enter new title (or press Enter to keep current): Buy groceries and cook dinner
   Enter new description (or press Enter to keep current): Need to buy ingredients for cooking
   ```

5. **Delete a task**:
   ```
   > delete 1
   Task 1 deleted successfully.
   ```

## Troubleshooting

- If you get an error about Python version, ensure you have Python 3.13+ installed
- If commands don't work, make sure you're in the project root directory
- If you encounter any issues, restart the application and try again

## Development

For developers contributing to this project:

1. Make sure to follow PEP 8 style guidelines
2. Add type hints to all function parameters and return values
3. Include docstrings for all functions and classes
4. Use meaningful variable names
5. Implement robust error handling with user-friendly messages