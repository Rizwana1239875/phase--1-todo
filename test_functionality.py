#!/usr/bin/env python3
"""
Test script to verify the Todo CLI application functionality.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_functionality():
    """Test all the core functionality of the Todo CLI application."""
    print("Testing Todo CLI Application functionality...\n")
    
    # Import the modules
    try:
        from models.task import TodoManager
        print("[OK] Successfully imported TodoManager")
    except ImportError as e:
        print(f"[ERROR] Failed to import TodoManager: {e}")
        return False

    try:
        from cli.interface import TodoCLIInterface
        print("[OK] Successfully imported TodoCLIInterface")
    except ImportError as e:
        print(f"[ERROR] Failed to import TodoCLIInterface: {e}")
        return False

    # Create a TodoManager instance
    try:
        todo_manager = TodoManager()
        print("[OK] Created TodoManager instance")
    except Exception as e:
        print(f"[ERROR] Failed to create TodoManager: {e}")
        return False

    # Test adding a task
    try:
        task_id = todo_manager.add_task('Test task', 'Test description')
        print(f"[OK] Added task with ID: {task_id}")
    except Exception as e:
        print(f"[ERROR] Failed to add task: {e}")
        return False

    # Test retrieving the task
    try:
        task = todo_manager.get_task(task_id)
        if task:
            print(f"[OK] Retrieved task: {task.title}")
        else:
            print("[ERROR] Failed to retrieve task")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to retrieve task: {e}")
        return False

    # Test updating the task
    try:
        success = todo_manager.update_task(task_id, 'Updated test task')
        if success:
            print("[OK] Updated task successfully")
        else:
            print("[ERROR] Failed to update task")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to update task: {e}")
        return False

    # Test marking as complete
    try:
        marked = todo_manager.mark_task(task_id)
        if marked:
            print("[OK] Marked task as complete/incomplete")
        else:
            print("[ERROR] Failed to mark task")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to mark task: {e}")
        return False

    # Test listing tasks
    try:
        tasks = todo_manager.list_tasks()
        print(f"[OK] Listed tasks: {len(tasks)} task(s) found")
    except Exception as e:
        print(f"[ERROR] Failed to list tasks: {e}")
        return False

    # Test deleting the task
    try:
        deleted = todo_manager.delete_task(task_id)
        if deleted:
            print("[OK] Deleted task successfully")
        else:
            print("[ERROR] Failed to delete task")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to delete task: {e}")
        return False

    # Test edge cases
    try:
        # Try to add a task with empty title (should raise ValueError)
        try:
            todo_manager.add_task('', 'Empty title test')
            print("[ERROR] Should have raised ValueError for empty title")
            return False
        except ValueError:
            print("[OK] Correctly raised ValueError for empty title")
        
        # Try to add a task with only whitespace title
        try:
            todo_manager.add_task('   ', 'Whitespace title test')
            print("[ERROR] Should have raised ValueError for whitespace title")
            return False
        except ValueError:
            print("[OK] Correctly raised ValueError for whitespace title")
        
        # Try to get a non-existent task
        nonexistent_task = todo_manager.get_task(999)
        if nonexistent_task is None:
            print("[OK] Correctly returned None for non-existent task")
        else:
            print("[ERROR] Should have returned None for non-existent task")
            return False
            
    except Exception as e:
        print(f"[ERROR] Error during edge case testing: {e}")
        return False

    print("\n[SUCCESS] All functionality tests passed!")
    return True

if __name__ == "__main__":
    success = test_functionality()
    if success:
        print("\n[TODAY] Todo CLI Application is fully functional!")
    else:
        print("\n[FAILED] Some functionality tests failed.")
        sys.exit(1)