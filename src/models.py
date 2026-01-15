"""
Task model for Todo App Phase-1
TASK-1: Create Task model
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single todo task."""
    
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = None
    updated_at: datetime = None
    
    def __post_init__(self):
        """Initialize timestamps if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
    
    def toggle_complete(self) -> None:
        """Toggle task completion status."""
        self.completed = not self.completed
        self.updated_at = datetime.now()
    
    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update task details."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        self.updated_at = datetime.now()
    
    def __str__(self) -> str:
        """String representation of task."""
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.id}. {self.title}"
    
    def detailed_str(self) -> str:
        """Detailed string representation."""
        status = "Completed" if self.completed else "Pending"
        lines = [
            f"ID: {self.id}",
            f"Title: {self.title}",
            f"Description: {self.description or 'N/A'}",
            f"Status: {status}",
            f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}",
            f"Updated: {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"
        ]
        return "\n".join(lines)
