# Day 1: Object-Oriented Programming Fundamentals

Welcome to Day 1 of your Python mastery journey! 🚀

## Today's Focus

Master the foundational concepts of Object-Oriented Programming:
- Classes and objects
- Encapsulation and properties
- Magic methods
- Instance, class, and static methods

## Folder Structure

```
day_01/
├── README.md              ← You are here
├── DAY_01_LESSON.md      ← Start here! Theory and concepts
├── examples/
│   └── basic_class.py    ← Study these examples
├── exercises/
│   └── task.py           ← Complete this exercise
├── tests/
│   └── test_task.py      ← Tests to verify your work
└── solutions/
    └── task_solution.py  ← Reference solution (check later!)
```

## Step-by-Step Guide

### 1. Read the Lesson (1.5 hours)

```bash
# Open and read carefully
open DAY_01_LESSON.md
```

Take notes in your own words. Understanding beats memorization!

### 2. Study Examples (30 minutes)

```bash
# Run the examples
cd examples
python basic_class.py
```

Experiment:
- Modify values and see what happens
- Try breaking things intentionally
- Add print statements to understand flow
- Comment out validation and see why it's needed

### 3. Complete the Exercise (1.5 hours)

```bash
# Open the exercise file
cd ../exercises
# Edit task.py and implement the Task class
```

**Important:** Type every line yourself. No copy-paste!

Test as you go:
```bash
python task.py  # Run the basic tests
```

### 4. Run Tests (30 minutes)

```bash
# Install pytest if you haven't
pip install pytest

# Run all tests
cd ..
pytest tests/test_task.py -v

# Run with details
pytest tests/test_task.py -v -s

# Run specific test
pytest tests/test_task.py -k "test_create_task_with_title_only"
```

Iterate until all tests pass! ✅

### 5. Compare with Solution (30 minutes)

Only after completing the exercise:

```bash
# Compare your solution
cd solutions
# Read task_solution.py
```

Questions to ask yourself:
- How is my solution different?
- What did I miss?
- What did I do better?
- What design trade-offs were made?

### 6. Experiment (30 minutes)

Go beyond the requirements:
- Add a priority attribute
- Add a created_at timestamp
- Make tasks hashable (implement `__hash__`)
- Add a due date with validation
- Create a TaskList class to manage multiple tasks

## Installation

If you haven't set up your environment:

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows

# Install dependencies
pip install pytest
```

## Testing Commands Reference

```bash
# Run all tests
pytest tests/test_task.py

# Verbose output
pytest tests/test_task.py -v

# Show print statements
pytest tests/test_task.py -s

# Stop at first failure
pytest tests/test_task.py -x

# Run specific test class
pytest tests/test_task.py::TestTaskInitialization

# Run specific test
pytest tests/test_task.py::TestTaskInitialization::test_create_task_with_title_only

# Show coverage
pytest tests/test_task.py --cov=task
```

## Common Issues & Solutions

### ImportError: No module named 'task'

**Solution:** Make sure you're running pytest from the `day_01` directory.

### Tests fail with "Task has no attribute '_title'"

**Solution:** You need to set `self._title = value` in the property setter, not `self.title = value`.

### Infinite recursion error

**Solution:** Store data in `_title`, `_description`, `_status` (with underscore) in the setters.

### "Empty title should raise ValueError" fails

**Solution:** Check for both empty string (`""`) and whitespace-only strings (`"   "`).

## Success Criteria

By end of day, you should be able to:

- [ ] Explain what a class and object are
- [ ] Understand and use `self` correctly
- [ ] Implement properties with `@property` decorator
- [ ] Implement `__init__`, `__str__`, `__repr__`, `__eq__`
- [ ] Know when to use instance vs class vs static methods
- [ ] Validate data in property setters
- [ ] Have all tests passing ✅
- [ ] Explain your design decisions

## Going Deeper

### Recommended Reading

- **Python docs:** https://docs.python.org/3/tutorial/classes.html
- **Real Python:** https://realpython.com/python3-object-oriented-programming/
- **Properties guide:** https://realpython.com/python-property/

### Questions to Ponder

1. Why do we use properties instead of getter/setter methods?
2. When would you use a class method? A static method?
3. What's the difference between `==` and `is`?
4. Why do we validate in setters rather than just in `__init__`?
5. How does `@property` actually work? (Decorators!)

### Challenge Yourself

Extend the Task class with:

```python
# Add priority
class Task:
    PRIORITY_LEVELS = {"low", "medium", "high"}
    
    def __init__(self, title, ..., priority="medium"):
        # Add priority property with validation
        pass

# Add timestamps
from datetime import datetime

class Task:
    def __init__(self, title, ...):
        self.created_at = datetime.now()
        self.completed_at = None
    
    def mark_complete(self):
        self.status = "completed"
        self.completed_at = datetime.now()

# Make hashable
class Task:
    def __hash__(self):
        return hash(self.title.lower())
    
    # Now you can use in sets!
    tasks = {task1, task2, task3}
```

## Getting Help

If you're stuck:

1. Read error messages carefully
2. Use `print()` to debug
3. Run tests one at a time
4. Re-read the lesson
5. Study the examples
6. Check the solution (last resort!)

## Next Steps

Once you complete Day 1:

- Move to Day 2: Inheritance and Polymorphism
- Keep your Day 1 code! We'll refactor it as we learn more
- Document your learnings in a journal

## Remember

> "The expert in anything was once a beginner."

Take your time. Understand deeply. Type everything yourself. You're building foundations that will last your entire career.

Happy coding! 🎉

