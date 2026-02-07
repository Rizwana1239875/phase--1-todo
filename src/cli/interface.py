"""
CLI interface for the Todo CLI application.

This module handles all user interface elements: displaying menus,
getting user input, formatting output, and processing commands.
"""

import sys
from typing import Optional
from src.models.task import TodoManager, Task


class TodoCLIInterface:
    """
    Handles the command-line interface for the Todo application.
    
    Attributes:
        todo_manager: The TodoManager instance to interact with
    """
    
    def __init__(self, todo_manager: TodoManager) -> None:
        """Initialize the CLI interface with a TodoManager."""
        self.todo_manager = todo_manager
    
    def display_menu(self) -> None:
        """Display the main menu options to the user."""
        print("\n=== Todo CLI Application ===")
        print("Available commands:")
        print("  add              - Add a new task")
        print("  list             - List all tasks")
        print("  update <id>      - Update a task by ID")
        print("  delete <id>      - Delete a task by ID")
        print("  mark <id>        - Toggle completion status of a task by ID")
        print("  exit             - Exit the application")
        print("  help             - Show this menu")
        print("=============================\n")
    
    def display_tasks(self, tasks: list) -> None:
        """
        Display a list of tasks in a formatted table.
        
        Args:
            tasks: List of Task objects to display
        """
        if not tasks:
            print("No tasks found.")
            return
        
        # Print header
        print(f"{'ID':<4} {'Title':<20} {'Description':<30} {'Status':<8}")
        print("-" * 65)
        
        # Print each task
        for task in tasks:
            # Truncate title and description if too long
            title = task.title[:17] + "..." if len(task.title) > 20 else task.title
            desc = task.description[:27] + "..." if task.description and len(task.description) > 30 else (task.description or "")
            
            # Format status
            status = "[x]" if task.completed else "[ ]"
            
            print(f"{task.id:<4} {title:<20} {desc:<30} {status:<8}")
    
    def get_user_input(self, prompt: str) -> str:
        """
        Get input from the user with a specified prompt.
        
        Args:
            prompt: The prompt to display to the user
            
        Returns:
            The user's input as a string
        """
        return input(prompt).strip()
    
    def handle_add_task(self) -> None:
        """Handle the add task command."""
        try:
            title = self.get_user_input("Enter title: ")
            if not title or title.strip() == "":
                print("Error: Task title cannot be empty.")
                return
            
            description_input = self.get_user_input("Enter description (optional, press Enter to skip): ")
            description = description_input if description_input else None
            
            task_id = self.todo_manager.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
            
            # Display updated task list
            self.display_updated_tasks()
            
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error adding task: {e}")
    
    def handle_list_tasks(self) -> None:
        """Handle the list tasks command."""
        tasks = self.todo_manager.list_tasks()
        self.display_tasks(tasks)
    
    def handle_update_task(self, task_id_str: str) -> None:
        """
        Handle the update task command.
        
        Args:
            task_id_str: String representation of the task ID
        """
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return
        
        # Check if task exists
        task = self.todo_manager.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        # Get new title (or keep existing)
        new_title_input = self.get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
        new_title = new_title_input if new_title_input else None
        
        # Get new description (or keep existing)
        current_desc = task.description if task.description else ""
        new_desc_input = self.get_user_input(f"Enter new description (current: '{current_desc}', press Enter to keep current): ")
        new_description = new_desc_input if new_desc_input != "" else None
        
        try:
            success = self.todo_manager.update_task(task_id, new_title, new_description)
            if success:
                print(f"Task {task_id} updated successfully.")
                
                # Display updated task list
                self.display_updated_tasks()
            else:
                print(f"Error: Failed to update task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_delete_task(self, task_id_str: str) -> None:
        """
        Handle the delete task command.
        
        Args:
            task_id_str: String representation of the task ID
        """
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return
        
        # Check if task exists before deletion
        task = self.todo_manager.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        success = self.todo_manager.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
            
            # Display updated task list
            self.display_updated_tasks()
        else:
            print(f"Error: Failed to delete task {task_id}.")
    
    def handle_mark_task(self, task_id_str: str) -> None:
        """
        Handle the mark task command.
        
        Args:
            task_id_str: String representation of the task ID
        """
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return
        
        # Check if task exists
        task = self.todo_manager.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        success = self.todo_manager.mark_task(task_id)
        if success:
            new_status = "complete" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {new_status}.")
            
            # Display updated task list
            self.display_updated_tasks()
        else:
            print(f"Error: Failed to mark task {task_id}.")
    
    def display_updated_tasks(self) -> None:
        """Display the updated task list after an operation."""
        print("\nUpdated task list:")
        tasks = self.todo_manager.list_tasks()
        self.display_tasks(tasks)
    
    def run(self) -> None:
        """Run the main CLI loop."""
        print("Welcome to the Todo CLI Application!")
        self.display_menu()
        
        while True:
            try:
                user_input = self.get_user_input("Enter command: ").lower().strip()
                
                if user_input == "exit":
                    print("Thank you for using Todo CLI. Goodbye!")
                    sys.exit(0)
                elif user_input == "help":
                    self.display_menu()
                elif user_input == "add":
                    self.handle_add_task()
                elif user_input == "list":
                    self.handle_list_tasks()
                elif user_input.startswith("update "):
                    parts = user_input.split(" ", 1)
                    if len(parts) == 2:
                        self.handle_update_task(parts[1])
                    else:
                        print("Usage: update <id>")
                elif user_input.startswith("delete "):
                    parts = user_input.split(" ", 1)
                    if len(parts) == 2:
                        self.handle_delete_task(parts[1])
                    else:
                        print("Usage: delete <id>")
                elif user_input.startswith("mark "):
                    parts = user_input.split(" ", 1)
                    if len(parts) == 2:
                        self.handle_mark_task(parts[1])
                    else:
                        print("Usage: mark <id>")
                else:
                    print(f"Unknown command: {user_input}")
                    self.display_menu()
                    
            except KeyboardInterrupt:
                print("\n\nReceived interrupt signal. Exiting...")
                sys.exit(0)
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                print("Please try again or type 'help' for available commands.")