"""
Todo App Phase-1 - Console-based CLI
TASK-8: CLI menu
"""

import sys
from storage import TaskStorage


class TodoApp:
    """Main Todo application with CLI interface."""
    
    def __init__(self):
        """Initialize the app with storage."""
        self.storage = TaskStorage()
    
    def display_menu(self) -> None:
        """Display the main menu."""
        print("\n" + "=" * 50)
        print("TODO APP - PHASE 1")
        print("=" * 50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Complete/Incomplete")
        print("6. Exit")
        print("=" * 50)
    
    def display_stats(self) -> None:
        """Display task statistics."""
        total = self.storage.count()
        completed = self.storage.count_completed()
        pending = self.storage.count_pending()
        print(f"\nStats: Total: {total} | Completed: {completed} | Pending: {pending}")
    
    def add_task(self) -> None:
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()
        
        if not title:
            print("❌ Error: Title cannot be empty!")
            return
        
        description = input("Enter task description (optional): ").strip()
        
        task = self.storage.add(title, description)
        print(f"✓ Task added successfully! (ID: {task.id})")
    
    def view_tasks(self) -> None:
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        tasks = self.storage.get_all()
        
        if not tasks:
            print("No tasks found. Add a task to get started!")
            return
        
        for task in tasks:
            print(task)
        
        self.display_stats()
        
        # Option to view detailed info
        detail_choice = input("\nView details for a task? (Enter ID or press Enter to skip): ").strip()
        if detail_choice.isdigit():
            task = self.storage.get_by_id(int(detail_choice))
            if task:
                print("\n" + "=" * 50)
                print(task.detailed_str())
                print("=" * 50)
            else:
                print("❌ Task not found!")
    
    def update_task(self) -> None:
        """Handle updating a task."""
        print("\n--- Update Task ---")
        
        if self.storage.count() == 0:
            print("No tasks to update!")
            return
        
        # Show tasks
        for task in self.storage.get_all():
            print(task)
        
        try:
            task_id = int(input("\nEnter task ID to update: ").strip())
            task = self.storage.get_by_id(task_id)
            
            if not task:
                print("❌ Task not found!")
                return
            
            print(f"\nCurrent title: {task.title}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            
            print(f"Current description: {task.description or 'N/A'}")
            new_description = input("Enter new description (or press Enter to keep current): ").strip()
            
            # Update only if new values provided
            title_to_update = new_title if new_title else None
            desc_to_update = new_description if new_description else None
            
            if title_to_update or desc_to_update:
                self.storage.update(task_id, title=title_to_update, description=desc_to_update)
                print("✓ Task updated successfully!")
            else:
                print("No changes made.")
                
        except ValueError:
            print("❌ Invalid input! Please enter a valid task ID.")
    
    def delete_task(self) -> None:
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        
        if self.storage.count() == 0:
            print("No tasks to delete!")
            return
        
        # Show tasks
        for task in self.storage.get_all():
            print(task)
        
        try:
            task_id = int(input("\nEnter task ID to delete: ").strip())
            
            # Confirm deletion
            confirm = input(f"Are you sure you want to delete task {task_id}? (y/n): ").strip().lower()
            
            if confirm == 'y':
                if self.storage.delete(task_id):
                    print("✓ Task deleted successfully!")
                else:
                    print("❌ Task not found!")
            else:
                print("Deletion cancelled.")
                
        except ValueError:
            print("❌ Invalid input! Please enter a valid task ID.")
    
    def toggle_task(self) -> None:
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Status ---")
        
        if self.storage.count() == 0:
            print("No tasks to toggle!")
            return
        
        # Show tasks
        for task in self.storage.get_all():
            print(task)
        
        try:
            task_id = int(input("\nEnter task ID to toggle: ").strip())
            task = self.storage.toggle_complete(task_id)
            
            if task:
                status = "completed" if task.completed else "pending"
                print(f"✓ Task marked as {status}!")
            else:
                print("❌ Task not found!")
                
        except ValueError:
            print("❌ Invalid input! Please enter a valid task ID.")
    
    def run(self) -> None:
        """Main application loop."""
        print("\n🎯 Welcome to Todo App Phase-1!")
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task()
            elif choice == '6':
                print("\n👋 Thank you for using Todo App! Goodbye!")
                sys.exit(0)
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 6.")
            
            input("\nPress Enter to continue...")


def main():
    """Entry point for the application."""
    app = TodoApp()
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
