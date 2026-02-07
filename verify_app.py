import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_application():
    """Test the Todo CLI application functionality."""
    print("Testing Todo CLI Application...")
    
    # Import the modules
    try:
        from models.task import TodoManager
        print("[OK] TodoManager imported successfully")
    except ImportError as e:
        print(f"[ERROR] Failed to import TodoManager: {e}")
        return False

    try:
        from cli.interface import TodoCLIInterface
        print("[OK] TodoCLIInterface imported successfully")
    except ImportError as e:
        print(f"[ERROR] Failed to import TodoCLIInterface: {e}")
        return False

    # Test the core functionality
    try:
        # Create a TodoManager instance
        manager = TodoManager()
        print("[OK] TodoManager instantiated successfully")
        
        # Test adding a task
        task_id = manager.add_task("Test Task", "This is a test task")
        print(f"[OK] Task added with ID: {task_id}")
        
        # Test retrieving the task
        task = manager.get_task(task_id)
        if task:
            print(f"[OK] Task retrieved: {task.title}")
        else:
            print("[ERROR] Failed to retrieve task")
            return False
        
        # Test updating the task
        success = manager.update_task(task_id, "Updated Test Task")
        if success:
            print("[OK] Task updated successfully")
        else:
            print("[ERROR] Failed to update task")
            return False
        
        # Test marking the task
        marked = manager.mark_task(task_id)
        if marked:
            print("[OK] Task marked successfully")
        else:
            print("[ERROR] Failed to mark task")
            return False
        
        # Test listing tasks
        tasks = manager.list_tasks()
        print(f"[OK] Listed tasks: {len(tasks)} task(s)")
        
        # Test deleting the task
        deleted = manager.delete_task(task_id)
        if deleted:
            print("[OK] Task deleted successfully")
        else:
            print("[ERROR] Failed to delete task")
            return False
        
        # Test edge cases
        try:
            manager.add_task("", "Empty title should fail")
            print("[ERROR] Should have failed with empty title")
            return False
        except ValueError:
            print("[OK] Correctly handled empty title")
        
        try:
            manager.add_task("   ", "Whitespace title should fail")
            print("[ERROR] Should have failed with whitespace title")
            return False
        except ValueError:
            print("[OK] Correctly handled whitespace title")
        
        print("\n[SUCCESS] All tests passed! The Todo CLI application is fully functional.")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_application()
    if success:
        print("\n[APP] The Todo CLI application is fully functional!")
    else:
        print("\n[APP] The Todo CLI application has issues.")
        sys.exit(1)