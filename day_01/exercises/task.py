"""
Day 1 Exercise: Build a Task Class

YOUR MISSION: Create a robust Task class that demonstrates OOP fundamentals.

Read the requirements carefully, then implement the Task class below.
Run the tests with: pytest tests/test_task.py
Iterate until all tests pass!

REQUIREMENTS:
1. Task has three attributes: title, description, and status
2. Title is required and cannot be empty string or whitespace
3. Description is optional (defaults to empty string)
4. Status must be one of: "pending", "in_progress", "completed"
5. Status defaults to "pending" when creating a task
6. All attributes should be accessed via properties (encapsulation)
7. Implement a method to mark task as complete
8. Implement proper __str__ and __repr__ methods
9. Implement __eq__ to compare tasks by title
10. Implement a class method to create a task from a dictionary

HINTS:
- Use @property decorator for controlled access
- Validate in property setters
- Remember: __str__ for users, __repr__ for developers
- Test frequently!

BONUS CHALLENGES (Optional):
- Add a 'priority' attribute (low, medium, high)
- Add a 'created_at' timestamp
- Add a method to check if task is overdue
- Make tasks hashable so they can be used in sets
"""


class Task:
    """A task with title, description, and status.
    
    This class represents a single task in a task management system.
    It demonstrates encapsulation, validation, and proper OOP design.
    
    Attributes:
        title: The task title (required, non-empty)
        description: Optional task description
        status: Task status (pending, in_progress, or completed)
    """
    
    # Class attribute: valid status values
    VALID_STATUSES = {"pending", "in_progress", "completed"}
    
    def __init__(self, title, description="", status="pending"):
        """Initialize a new task.
        
        Args:
            title: The task title (required, must be non-empty)
            description: Optional task description (default: "")
            status: Task status (default: "pending")
            
        Raises:
            ValueError: If title is empty or status is invalid
        """
        # TODO: Implement initialization
        # Hint: Use property setters for validation
        pass
    
    # ========================================================================
    # Properties: Implement controlled access to attributes
    # ========================================================================
    
    @property
    def title(self):
        """Get the task title."""
        # TODO: Implement getter
        pass
    
    @title.setter
    def title(self, value):
        """Set the task title with validation.
        
        Args:
            value: The new title
            
        Raises:
            ValueError: If title is empty or only whitespace
        """
        # TODO: Implement setter with validation
        # Hint: Check if value is a string, not empty, and not just whitespace
        pass
    
    @property
    def description(self):
        """Get the task description."""
        # TODO: Implement getter
        pass
    
    @description.setter
    def description(self, value):
        """Set the task description.
        
        Args:
            value: The new description
        """
        # TODO: Implement setter
        # Hint: Description doesn't need validation (can be empty)
        pass
    
    @property
    def status(self):
        """Get the task status."""
        # TODO: Implement getter
        pass
    
    @status.setter
    def status(self, value):
        """Set the task status with validation.
        
        Args:
            value: The new status
            
        Raises:
            ValueError: If status is not one of the valid values
        """
        # TODO: Implement setter with validation
        # Hint: Check if value is in VALID_STATUSES
        pass
    
    # ========================================================================
    # Instance Methods: Behavior of the task
    # ========================================================================
    
    def mark_complete(self):
        """Mark this task as completed."""
        # TODO: Implement
        # Hint: Change status to "completed"
        pass
    
    def mark_in_progress(self):
        """Mark this task as in progress."""
        # TODO: Implement
        # Hint: Change status to "in_progress"
        pass
    
    def is_completed(self):
        """Check if task is completed.
        
        Returns:
            bool: True if task is completed, False otherwise
        """
        # TODO: Implement
        pass
    
    # ========================================================================
    # Magic Methods: Make your class behave naturally
    # ========================================================================
    
    def __str__(self):
        """Return user-friendly string representation.
        
        Format: "[STATUS] Title: description"
        Example: "[pending] Buy milk: Get organic milk from store"
        
        Returns:
            str: User-friendly representation
        """
        # TODO: Implement
        # Hint: Include status (in brackets), title, and description
        pass
    
    def __repr__(self):
        """Return developer-friendly representation.
        
        Should be unambiguous and ideally copy-pasteable to recreate object.
        Format: Task(title='...', description='...', status='...')
        
        Returns:
            str: Developer-friendly representation
        """
        # TODO: Implement
        # Hint: Show all attributes clearly
        pass
    
    def __eq__(self, other):
        """Compare tasks for equality based on title.
        
        Two tasks are equal if they have the same title (case-insensitive).
        
        Args:
            other: Another object to compare with
            
        Returns:
            bool: True if tasks have same title, False otherwise
        """
        # TODO: Implement
        # Hint: Check if other is a Task, then compare titles (case-insensitive)
        pass
    
    # ========================================================================
    # Class Method: Alternative constructor
    # ========================================================================
    
    @classmethod
    def from_dict(cls, data):
        """Create a Task from a dictionary.
        
        This is an alternative constructor that's useful when loading
        tasks from JSON or a database.
        
        Args:
            data: Dictionary with 'title', optional 'description', optional 'status'
            
        Returns:
            Task: A new Task instance
            
        Raises:
            KeyError: If 'title' is missing from dictionary
            
        Example:
            task = Task.from_dict({
                'title': 'Buy milk',
                'description': 'Get organic milk',
                'status': 'pending'
            })
        """
        # TODO: Implement
        # Hint: Extract values from dict, use .get() for optional fields
        pass


# ============================================================================
# Test your implementation here before running pytest
# ============================================================================

if __name__ == "__main__":
    print("Testing your Task class...")
    print("=" * 70)
    
    try:
        # Test 1: Basic creation
        print("\n1. Creating a basic task...")
        task = Task("Buy groceries")
        print(f"   Created: {task}")
        print(f"   Repr: {repr(task)}")
        
        # Test 2: Full task with description
        print("\n2. Creating task with description...")
        task2 = Task("Write report", "Q4 financial report")
        print(f"   Created: {task2}")
        
        # Test 3: Status changes
        print("\n3. Changing task status...")
        task2.mark_in_progress()
        print(f"   Status: {task2.status}")
        task2.mark_complete()
        print(f"   Completed: {task2.is_completed()}")
        
        # Test 4: Validation
        print("\n4. Testing validation...")
        try:
            bad_task = Task("")  # Should raise ValueError
            print("   ERROR: Empty title should have raised ValueError!")
        except ValueError as e:
            print(f"   ✓ Caught error: {e}")
        
        # Test 5: Equality
        print("\n5. Testing equality...")
        task3 = Task("Buy groceries")
        print(f"   task == task3? {task == task3}")
        
        # Test 6: From dict
        print("\n6. Creating from dictionary...")
        task4 = Task.from_dict({
            'title': 'Review code',
            'description': 'Review PR #123',
            'status': 'in_progress'
        })
        print(f"   Created: {task4}")
        
        print("\n" + "=" * 70)
        print("Basic tests passed! Now run: pytest tests/test_task.py")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Keep working on your implementation!")
        import traceback
        traceback.print_exc()
