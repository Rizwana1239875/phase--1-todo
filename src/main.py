"""
Main entry point for the Todo CLI application.

This module contains the main function that initializes the application
components and starts the command-line interface.
"""

from models.task import TodoManager
from cli.interface import TodoCLIInterface


def main() -> None:
    """Main function to run the Todo CLI application."""
    # Initialize the TodoManager
    todo_manager = TodoManager()
    
    # Initialize the CLI interface with the TodoManager
    cli_interface = TodoCLIInterface(todo_manager)
    
    # Run the application
    cli_interface.run()


if __name__ == "__main__":
    main()