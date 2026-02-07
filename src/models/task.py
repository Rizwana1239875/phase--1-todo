"""
Task model for the Todo CLI application.

This module contains the Task data class and TodoManager class for handling
all task operations.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Task:
    """
    Represents a single task in the Todo application.
    
    Attributes:
        id: Unique identifier for the task
        title: The title or name of the task (required, non-empty)
        description: Optional detailed description of the task
        completed: Indicates whether the task is completed (default False)
    """
    id: int
    title: str
    description: Optional[str]
    completed: bool = False


class TodoManager:
    """
    Manages the collection of tasks and provides operations for manipulating them.
    
    Attributes:
        _tasks: Internal storage of tasks indexed by ID
        _next_id: Tracks the next available ID for new tasks
    """
    
    def __init__(self) -> None:
        """Initialize the TodoManager with empty tasks and starting ID."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = None) -> int:
        """
        Create a new task with the given title and optional description.
        
        Args:
            title: The title of the task (required, non-empty)
            description: Optional description of the task
            
        Returns:
            The ID of the newly created task
            
        Raises:
            ValueError: If title is empty or consists only of whitespace
        """
        if not title or title.strip() == "":
            raise ValueError("Task title cannot be empty or consist only of whitespace")
        
        task_id = self._next_id
        task = Task(id=task_id, title=title.strip(), description=description, completed=False)
        self._tasks[task_id] = task
        self._next_id += 1
        
        return task_id
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update the title and/or description of a task.
        
        Args:
            task_id: The ID of the task to update
            title: New title (if provided, otherwise keep existing)
            description: New description (if provided, otherwise keep existing)
            
        Returns:
            True if successful, False if task doesn't exist
        """
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        
        # Update title if provided
        if title is not None:
            if not title or title.strip() == "":
                raise ValueError("Task title cannot be empty or consist only of whitespace")
            task.title = title.strip()
        
        # Update description if provided
        if description is not None:
            task.description = description
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task by its ID.
        
        Args:
            task_id: The ID of the task to remove
            
        Returns:
            True if successful, False if task doesn't exist
        """
        if task_id not in self._tasks:
            return False
        
        del self._tasks[task_id]
        return True
    
    def mark_task(self, task_id: int) -> bool:
        """
        Toggle the completed status of a task.
        
        Args:
            task_id: The ID of the task to toggle
            
        Returns:
            True if successful, False if task doesn't exist
        """
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        task.completed = not task.completed
        return True
    
    def list_tasks(self) -> List[Task]:
        """
        Return a list of all tasks sorted by ID.
        
        Returns:
            A list of all tasks sorted by ID, or an empty list if no tasks exist
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)