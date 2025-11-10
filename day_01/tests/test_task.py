"""
Day 1 Tests: Task Class

These tests verify your Task implementation.
Run with: pytest tests/test_task.py

To see more details: pytest tests/test_task.py -v
To see print statements: pytest tests/test_task.py -s
"""

import pytest
import sys
from pathlib import Path

# Add exercises directory to path
exercises_path = Path(__file__).parent.parent / "exercises"
sys.path.insert(0, str(exercises_path))

from task import Task


class TestTaskInitialization:
    """Test task creation and initialization."""
    
    def test_create_task_with_title_only(self):
        """Task can be created with just a title."""
        task = Task("Buy milk")
        assert task.title == "Buy milk"
        assert task.description == ""
        assert task.status == "pending"
    
    def test_create_task_with_description(self):
        """Task can be created with title and description."""
        task = Task("Buy milk", "Get organic milk from Whole Foods")
        assert task.title == "Buy milk"
        assert task.description == "Get organic milk from Whole Foods"
        assert task.status == "pending"
    
    def test_create_task_with_status(self):
        """Task can be created with specific status."""
        task = Task("Buy milk", "Get organic", "in_progress")
        assert task.status == "in_progress"
    
    def test_empty_title_raises_error(self):
        """Creating task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="title"):
            Task("")
    
    def test_whitespace_title_raises_error(self):
        """Creating task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="title"):
            Task("   ")
    
    def test_invalid_status_raises_error(self):
        """Creating task with invalid status raises ValueError."""
        with pytest.raises(ValueError, match="status"):
            Task("Buy milk", status="invalid_status")


class TestTaskProperties:
    """Test property getters and setters."""
    
    def test_get_title(self):
        """Can get task title via property."""
        task = Task("Test task")
        assert task.title == "Test task"
    
    def test_set_title(self):
        """Can set task title via property."""
        task = Task("Old title")
        task.title = "New title"
        assert task.title == "New title"
    
    def test_set_empty_title_raises_error(self):
        """Setting empty title raises ValueError."""
        task = Task("Original title")
        with pytest.raises(ValueError):
            task.title = ""
    
    def test_set_whitespace_title_raises_error(self):
        """Setting whitespace-only title raises ValueError."""
        task = Task("Original title")
        with pytest.raises(ValueError):
            task.title = "  \n  "
    
    def test_get_description(self):
        """Can get task description via property."""
        task = Task("Title", "Description")
        assert task.description == "Description"
    
    def test_set_description(self):
        """Can set task description via property."""
        task = Task("Title")
        task.description = "New description"
        assert task.description == "New description"
    
    def test_description_can_be_empty(self):
        """Description can be set to empty string."""
        task = Task("Title", "Original description")
        task.description = ""
        assert task.description == ""
    
    def test_get_status(self):
        """Can get task status via property."""
        task = Task("Title", status="completed")
        assert task.status == "completed"
    
    def test_set_status(self):
        """Can set task status via property."""
        task = Task("Title")
        task.status = "in_progress"
        assert task.status == "in_progress"
    
    def test_set_invalid_status_raises_error(self):
        """Setting invalid status raises ValueError."""
        task = Task("Title")
        with pytest.raises(ValueError, match="status"):
            task.status = "bogus_status"


class TestTaskMethods:
    """Test task instance methods."""
    
    def test_mark_complete(self):
        """mark_complete() sets status to completed."""
        task = Task("Test task")
        task.mark_complete()
        assert task.status == "completed"
    
    def test_mark_in_progress(self):
        """mark_in_progress() sets status to in_progress."""
        task = Task("Test task")
        task.mark_in_progress()
        assert task.status == "in_progress"
    
    def test_is_completed_returns_true_when_completed(self):
        """is_completed() returns True for completed tasks."""
        task = Task("Test task", status="completed")
        assert task.is_completed() is True
    
    def test_is_completed_returns_false_when_not_completed(self):
        """is_completed() returns False for non-completed tasks."""
        task = Task("Test task", status="pending")
        assert task.is_completed() is False
        
        task.status = "in_progress"
        assert task.is_completed() is False


class TestTaskMagicMethods:
    """Test magic methods (__str__, __repr__, __eq__)."""
    
    def test_str_includes_status(self):
        """__str__ includes the status."""
        task = Task("Buy milk")
        string_repr = str(task)
        assert "pending" in string_repr.lower()
        assert "Buy milk" in string_repr
    
    def test_str_includes_description(self):
        """__str__ includes the description."""
        task = Task("Buy milk", "Get organic")
        string_repr = str(task)
        assert "Get organic" in string_repr
    
    def test_str_format(self):
        """__str__ has expected format."""
        task = Task("Test", "Description", "in_progress")
        string_repr = str(task)
        # Should contain key components
        assert "Test" in string_repr
        assert "Description" in string_repr
        assert "in_progress" in string_repr
    
    def test_repr_is_unambiguous(self):
        """__repr__ returns unambiguous representation."""
        task = Task("Buy milk", "Get organic", "pending")
        repr_str = repr(task)
        
        # Should include class name and all attributes
        assert "Task" in repr_str
        assert "Buy milk" in repr_str
        assert "Get organic" in repr_str
        assert "pending" in repr_str
    
    def test_repr_shows_all_attributes(self):
        """__repr__ shows title, description, and status."""
        task = Task("Test", "Desc", "completed")
        repr_str = repr(task)
        
        assert "title" in repr_str.lower()
        assert "Test" in repr_str
        assert "Desc" in repr_str
        assert "completed" in repr_str
    
    def test_equal_tasks_with_same_title(self):
        """Tasks with same title are equal."""
        task1 = Task("Buy milk")
        task2 = Task("Buy milk")
        assert task1 == task2
    
    def test_equal_tasks_ignore_case(self):
        """Task equality is case-insensitive."""
        task1 = Task("Buy Milk")
        task2 = Task("buy milk")
        assert task1 == task2
    
    def test_unequal_tasks_with_different_titles(self):
        """Tasks with different titles are not equal."""
        task1 = Task("Buy milk")
        task2 = Task("Buy bread")
        assert task1 != task2
    
    def test_equal_ignores_description_and_status(self):
        """Task equality only considers title."""
        task1 = Task("Buy milk", "Organic", "pending")
        task2 = Task("Buy milk", "Regular", "completed")
        assert task1 == task2
    
    def test_not_equal_to_non_task(self):
        """Task is not equal to non-Task objects."""
        task = Task("Buy milk")
        assert task != "Buy milk"
        assert task != 42
        assert task != None


class TestTaskClassMethods:
    """Test class methods (alternative constructors)."""
    
    def test_from_dict_with_all_fields(self):
        """from_dict() creates task with all fields."""
        data = {
            'title': 'Buy milk',
            'description': 'Get organic',
            'status': 'completed'
        }
        task = Task.from_dict(data)
        
        assert task.title == 'Buy milk'
        assert task.description == 'Get organic'
        assert task.status == 'completed'
    
    def test_from_dict_with_only_title(self):
        """from_dict() works with only title."""
        data = {'title': 'Buy milk'}
        task = Task.from_dict(data)
        
        assert task.title == 'Buy milk'
        assert task.description == ""
        assert task.status == "pending"
    
    def test_from_dict_missing_title_raises_error(self):
        """from_dict() raises error if title is missing."""
        data = {'description': 'Some description'}
        with pytest.raises(KeyError):
            Task.from_dict(data)
    
    def test_from_dict_validates_status(self):
        """from_dict() validates status."""
        data = {'title': 'Test', 'status': 'invalid'}
        with pytest.raises(ValueError):
            Task.from_dict(data)


class TestTaskValidation:
    """Test validation logic comprehensively."""
    
    def test_title_must_be_string(self):
        """Title validation handles non-string values."""
        # Note: This test depends on your implementation
        # You might choose to convert to string or raise error
        with pytest.raises((TypeError, ValueError)):
            Task(123)
    
    def test_status_is_validated_on_init(self):
        """Status is validated during initialization."""
        with pytest.raises(ValueError):
            Task("Title", status="not_a_status")
    
    def test_status_is_validated_on_set(self):
        """Status is validated when setting property."""
        task = Task("Title")
        with pytest.raises(ValueError):
            task.status = "not_a_status"


class TestTaskEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_very_long_title(self):
        """Task handles very long titles."""
        long_title = "A" * 1000
        task = Task(long_title)
        assert task.title == long_title
    
    def test_unicode_in_title(self):
        """Task handles unicode characters."""
        task = Task("Buy 牛奶 🥛")
        assert task.title == "Buy 牛奶 🥛"
    
    def test_multiple_status_changes(self):
        """Task handles multiple status transitions."""
        task = Task("Test")
        
        task.mark_in_progress()
        assert task.status == "in_progress"
        
        task.mark_complete()
        assert task.status == "completed"
        
        # Can go back to pending
        task.status = "pending"
        assert task.status == "pending"
    
    def test_independent_instances(self):
        """Each task instance is independent."""
        task1 = Task("Task 1")
        task2 = Task("Task 2")
        
        task1.mark_complete()
        
        assert task1.status == "completed"
        assert task2.status == "pending"  # Not affected


# ============================================================================
# Run tests with additional information
# ============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])

