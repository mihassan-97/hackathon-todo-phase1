"""
In-memory storage for Todo App Phase-1
TASK-2: In-memory storage
"""

from typing import List, Optional
from models import Task


class TaskStorage:
    """In-memory storage for tasks."""
    
    def __init__(self):
        """Initialize empty task list."""
        self._tasks: List[Task] = []
        self._next_id: int = 1
    
    def add(self, title: str, description: str = "") -> Task:
        """
        Add a new task.
        TASK-3: Add task
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks.append(task)
        self._next_id += 1
        return task
    
    def get_all(self) -> List[Task]:
        """
        Get all tasks.
        TASK-4: List tasks
        """
        return self._tasks.copy()
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def update(self, task_id: int, title: Optional[str] = None, 
               description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task.
        TASK-5: Update task
        """
        task = self.get_by_id(task_id)
        if task:
            task.update(title=title, description=description)
            return task
        return None
    
    def delete(self, task_id: int) -> bool:
        """
        Delete a task.
        TASK-6: Delete task
        """
        task = self.get_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False
    
    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """
        Toggle task completion status.
        TASK-7: Toggle complete
        """
        task = self.get_by_id(task_id)
        if task:
            task.toggle_complete()
            return task
        return None
    
    def count(self) -> int:
        """Get total number of tasks."""
        return len(self._tasks)
    
    def count_completed(self) -> int:
        """Get number of completed tasks."""
        return sum(1 for task in self._tasks if task.completed)
    
    def count_pending(self) -> int:
        """Get number of pending tasks."""
        return sum(1 for task in self._tasks if not task.completed)
