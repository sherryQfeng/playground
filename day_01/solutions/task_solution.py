"""
Day 1 Solution: Task Class

This is a complete, well-documented solution to the Task exercise.

⚠️  IMPORTANT: Try to complete the exercise yourself first!
Only look at this solution after:
1. You've attempted the exercise
2. You've run the tests
3. You're stuck or want to compare approaches

This solution demonstrates:
- Proper encapsulation with properties
- Validation in setters
- Magic methods for natural behavior
- Class methods as alternative constructors
- Comprehensive documentation
- Clean, readable code
"""


class Task:
    """A task with title, description, and status.
    
    This class represents a single task in a task management system.
    It demonstrates encapsulation, validation, and proper OOP design.
    
    Attributes:
        title (str): The task title (required, non-empty)
        description (str): Optional task description
        status (str): Task status (pending, in_progress, or completed)
    
    Example:
        >>> task = Task("Buy milk", "Get organic milk")
        >>> task.mark_in_progress()
        >>> print(task)
        [in_progress] Buy milk: Get organic milk
        >>> task.mark_complete()
        >>> task.is_completed()
        True
    """
    
    # Class attribute: valid status values
    # Using a set for O(1) lookup performance
    VALID_STATUSES = {"pending", "in_progress", "completed"}
    
    def __init__(self, title, description="", status="pending"):
        """Initialize a new task.
        
        Args:
            title (str): The task title (required, must be non-empty)
            description (str): Optional task description (default: "")
            status (str): Task status (default: "pending")
            
        Raises:
            ValueError: If title is empty or status is invalid
            
        Note:
            We use property setters for validation, so validation
            logic is in one place and reused.
        """
        # Use property setters for validation
        # This ensures validation happens both on init and when setting later
        self.title = title
        self.description = description
        self.status = status
    
    # ========================================================================
    # Properties: Controlled access to attributes
    # ========================================================================
    
    @property
    def title(self):
        """Get the task title.
        
        Returns:
            str: The task title
        """
        return self._title
    
    @title.setter
    def title(self, value):
        """Set the task title with validation.
        
        Args:
            value: The new title
            
        Raises:
            ValueError: If title is empty or only whitespace
            TypeError: If title is not a string
            
        Note:
            We store in _title (with underscore) to avoid infinite recursion.
            The property provides controlled access to this private attribute.
        """
        # Type checking
        if not isinstance(value, str):
            raise TypeError("Title must be a string")
        
        # Validation: title cannot be empty or just whitespace
        if not value or not value.strip():
            raise ValueError("title cannot be empty")
        
        # Store in private attribute
        self._title = value
    
    @property
    def description(self):
        """Get the task description.
        
        Returns:
            str: The task description
        """
        return self._description
    
    @description.setter
    def description(self, value):
        """Set the task description.
        
        Args:
            value (str): The new description
            
        Note:
            Description doesn't need validation - it can be empty.
            But we still use a property for consistency and future extensibility.
        """
        # Ensure it's a string
        if not isinstance(value, str):
            value = str(value)
        
        self._description = value
    
    @property
    def status(self):
        """Get the task status.
        
        Returns:
            str: The task status (one of VALID_STATUSES)
        """
        return self._status
    
    @status.setter
    def status(self, value):
        """Set the task status with validation.
        
        Args:
            value (str): The new status
            
        Raises:
            ValueError: If status is not one of the valid values
            
        Note:
            We validate against VALID_STATUSES to ensure data integrity.
            This prevents typos and invalid states.
        """
        if value not in self.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of {self.VALID_STATUSES}, got '{value}'"
            )
        
        self._status = value
    
    # ========================================================================
    # Instance Methods: Task behavior
    # ========================================================================
    
    def mark_complete(self):
        """Mark this task as completed.
        
        This is a convenience method. Could also do: task.status = "completed"
        But this is more expressive and self-documenting.
        """
        self.status = "completed"
    
    def mark_in_progress(self):
        """Mark this task as in progress.
        
        Use this when you start working on a task.
        """
        self.status = "in_progress"
    
    def is_completed(self):
        """Check if task is completed.
        
        Returns:
            bool: True if task is completed, False otherwise
            
        Note:
            Using a method instead of property because this is a query
            (asking a question) rather than accessing an attribute.
        """
        return self.status == "completed"
    
    # ========================================================================
    # Magic Methods: Natural behavior
    # ========================================================================
    
    def __str__(self):
        """Return user-friendly string representation.
        
        Format: "[STATUS] Title: description"
        
        Returns:
            str: User-friendly representation
            
        Examples:
            [pending] Buy milk: Get organic milk from store
            [completed] Review code
        """
        # Format: [status] title: description
        # But omit description if empty for cleaner output
        if self.description:
            return f"[{self.status}] {self.title}: {self.description}"
        else:
            return f"[{self.status}] {self.title}"
    
    def __repr__(self):
        """Return developer-friendly representation.
        
        Should be unambiguous and ideally copy-pasteable to recreate object.
        
        Returns:
            str: Developer-friendly representation
            
        Note:
            Using !r in f-string adds quotes around strings, making it
            more copy-pasteable: Task(title='Buy milk', ...)
        """
        return (
            f"Task(title={self.title!r}, "
            f"description={self.description!r}, "
            f"status={self.status!r})"
        )
    
    def __eq__(self, other):
        """Compare tasks for equality based on title.
        
        Two tasks are equal if they have the same title (case-insensitive).
        This allows finding duplicates regardless of status or description.
        
        Args:
            other: Another object to compare with
            
        Returns:
            bool: True if tasks have same title, False otherwise
            
        Note:
            We implement __eq__ but not __hash__ in this version.
            If you want to use tasks in sets/dicts, implement __hash__ too.
        """
        # Type checking: only equal to other Task instances
        if not isinstance(other, Task):
            return False
        
        # Compare titles, case-insensitive
        return self.title.lower() == other.title.lower()
    
    # Optional: Implement __hash__ to make tasks hashable
    # def __hash__(self):
    #     """Make task hashable based on title."""
    #     return hash(self.title.lower())
    
    # ========================================================================
    # Class Method: Alternative constructor
    # ========================================================================
    
    @classmethod
    def from_dict(cls, data):
        """Create a Task from a dictionary.
        
        This is an alternative constructor that's useful when loading
        tasks from JSON, database, or any dictionary-like source.
        
        Args:
            data (dict): Dictionary with 'title', optional 'description', 
                        optional 'status'
            
        Returns:
            Task: A new Task instance
            
        Raises:
            KeyError: If 'title' is missing from dictionary
            ValueError: If data contains invalid values (e.g., bad status)
            
        Example:
            >>> data = {'title': 'Buy milk', 'description': 'Organic', 
            ...         'status': 'pending'}
            >>> task = Task.from_dict(data)
            >>> print(task.title)
            Buy milk
            
        Note:
            Using cls() instead of Task() makes this work correctly
            even if Task is subclassed.
        """
        # Extract title (required)
        title = data['title']  # Will raise KeyError if missing
        
        # Extract optional fields with defaults
        description = data.get('description', '')
        status = data.get('status', 'pending')
        
        # Create and return instance
        # Validation happens in __init__ via property setters
        return cls(title, description, status)


# ============================================================================
# Alternative Implementations & Discussion
# ============================================================================

"""
ALTERNATIVE 1: Using dataclasses (Python 3.7+)

from dataclasses import dataclass, field

@dataclass
class Task:
    title: str
    description: str = ""
    status: str = "pending"
    
    def __post_init__(self):
        # Validation after dataclass initialization
        if not self.title.strip():
            raise ValueError("Title cannot be empty")
        if self.status not in {"pending", "in_progress", "completed"}:
            raise ValueError("Invalid status")

Pros:
- Less boilerplate
- Automatic __init__, __repr__, __eq__
- Type hints built-in

Cons:
- Less control over initialization
- Properties require more work
- Less learning value for OOP fundamentals!


ALTERNATIVE 2: Using validators library

from typing import Literal

class Task:
    def __init__(
        self, 
        title: str, 
        description: str = "",
        status: Literal["pending", "in_progress", "completed"] = "pending"
    ):
        # Use type hints + runtime validation
        ...

Pros:
- Type safety
- Clear API
- IDE support

Cons:
- External dependency
- Runtime overhead


WHY WE CHOSE THE PROPERTY APPROACH:

1. Educational value: Learn property decorator
2. Validation in one place: Both init and later changes
3. Clean API: task.title = "new" instead of task.set_title("new")
4. Pythonic: Properties are the "Python way"
5. Flexible: Easy to add computed properties later
6. No external dependencies


DESIGN DECISIONS EXPLAINED:

1. Why case-insensitive equality?
   - "Buy Milk" and "buy milk" are likely duplicates
   - User-friendly duplicate detection
   - Trade-off: Less strict, but more practical

2. Why equality based only on title?
   - Same task can have different descriptions (updates)
   - Same task can change status
   - Title is the primary identifier
   
3. Why not implement __hash__?
   - If we implement __hash__, we must ensure:
     hash(a) == hash(b) whenever a == b
   - With mutable status/description, this gets tricky
   - For Day 1, we keep it simple
   - In production, you might make task immutable or hash on ID

4. Why store in _title instead of title?
   - Avoid infinite recursion: property setter calling itself
   - Convention: _ prefix means "internal implementation detail"
   - Not truly private, but signals "don't access directly"


WHAT YOU SHOULD LEARN FROM THIS:

1. Properties are powerful: Clean API + validation
2. Validation should be centralized (DRY principle)
3. Magic methods make objects behave naturally
4. Documentation matters: Future you will thank present you
5. Design is about trade-offs: No perfect solution
6. Code should be self-explanatory with good names


NEXT STEPS:

1. Type the solution yourself (don't copy!)
2. Run the tests: pytest tests/test_task.py
3. Experiment: Add features, break things, learn
4. Read the code critically: Would you do anything differently?
5. Refactor: Can you improve this solution?
"""


# ============================================================================
# Testing the solution
# ============================================================================

if __name__ == "__main__":
    print("Testing Task solution...")
    print("=" * 70)
    
    # Create tasks
    task1 = Task("Buy groceries", "Milk, eggs, bread")
    task2 = Task("Review PR #123")
    task3 = Task.from_dict({
        'title': 'Write tests',
        'description': 'Cover edge cases',
        'status': 'in_progress'
    })
    
    print("\nCreated tasks:")
    print(f"  Task 1: {task1}")
    print(f"  Task 2: {task2}")
    print(f"  Task 3: {task3}")
    
    print("\nRepr (developer view):")
    print(f"  {repr(task1)}")
    
    print("\nChanging status:")
    task1.mark_in_progress()
    print(f"  Task 1: {task1}")
    task1.mark_complete()
    print(f"  Task 1: {task1}")
    print(f"  Is completed? {task1.is_completed()}")
    
    print("\nTesting equality:")
    task4 = Task("Buy groceries")
    print(f"  task1 == task4? {task1 == task4}")  # True (same title)
    
    print("\nTesting validation:")
    try:
        bad_task = Task("")
    except ValueError as e:
        print(f"  ✓ Caught error: {e}")
    
    try:
        task1.status = "invalid"
    except ValueError as e:
        print(f"  ✓ Caught error: {e}")
    
    print("\n" + "=" * 70)
    print("Solution works! Run pytest to verify all tests pass.")
    print("=" * 70)

