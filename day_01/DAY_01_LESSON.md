# Day 1: Object-Oriented Programming Fundamentals

## 🎯 Learning Objectives

By the end of today, you will:
- Understand classes and objects deeply
- Master encapsulation and information hiding
- Use properties for controlled attribute access
- Implement magic methods (`__init__`, `__str__`, `__repr__`)
- Know when to use instance, class, and static methods
- Write your first well-designed Python class with tests

## 📚 Theory (Read Carefully - 1.5 hours)

### 1. What is Object-Oriented Programming?

OOP is a programming paradigm that organizes code around **objects** rather than functions and logic. Objects bundle **data** (attributes) and **behavior** (methods) together.

**Key Concepts:**
- **Class**: A blueprint or template for creating objects
- **Object**: An instance of a class with its own data
- **Attribute**: Data stored in an object
- **Method**: A function that belongs to a class/object

**Why OOP?**
- **Encapsulation**: Group related data and functions
- **Reusability**: Write once, use many times
- **Maintainability**: Easier to understand and modify
- **Modeling**: Represents real-world entities naturally

---

### 2. Classes and Objects

#### Basic Class Definition

```python
class Task:
    """A simple task class."""
    
    def __init__(self, title):
        """Initialize a task with a title."""
        self.title = title
    
    def display(self):
        """Display the task."""
        print(f"Task: {self.title}")
```

**Anatomy:**
- `class Task:` - Defines a new class named Task
- `__init__` - Special method called when creating an object (constructor)
- `self` - Reference to the current instance
- `self.title` - Instance attribute

#### Creating Objects (Instances)

```python
# Create two different task objects
task1 = Task("Write documentation")
task2 = Task("Review code")

# Each has its own data
task1.display()  # Task: Write documentation
task2.display()  # Task: Review code
```

**Key Point:** Each object is independent with its own attributes!

---

### 3. The `self` Parameter

`self` is **not** a keyword—it's a convention. It refers to the instance calling the method.

```python
class Counter:
    def __init__(self):
        self.count = 0
    
    def increment(self):
        self.count += 1  # Modifies THIS instance's count
    
    def get_count(self):
        return self.count  # Returns THIS instance's count

c1 = Counter()
c2 = Counter()

c1.increment()
c1.increment()
c2.increment()

print(c1.get_count())  # 2
print(c2.get_count())  # 1
```

**Why `self`?**
- Python passes the instance automatically as the first argument
- You could name it anything, but `self` is the universal convention
- It's explicit: you always know you're accessing instance data

---

### 4. Encapsulation and Information Hiding

**Encapsulation** means bundling data and methods that operate on that data within a class. **Information hiding** means restricting direct access to some components.

#### Public, Protected, and Private

Python uses naming conventions:

```python
class BankAccount:
    def __init__(self, balance):
        self.account_id = "12345"        # Public
        self._balance = balance          # Protected (convention)
        self.__pin = "1234"              # Private (name mangling)
    
    def get_balance(self):
        """Public method to access protected data."""
        return self._balance
    
    def __validate_pin(self, pin):
        """Private method."""
        return pin == self.__pin
```

**Conventions:**
- `attribute` - Public: accessible anywhere
- `_attribute` - Protected: internal use, but accessible
- `__attribute` - Private: name mangled to `_ClassName__attribute`

**Important:** These are conventions, not enforced! Python trusts programmers. But follow them for good design.

#### Why Hide Information?

```python
# BAD: Direct access allows invalid states
account = BankAccount(1000)
account._balance = -5000  # Oops! Negative balance

# GOOD: Controlled access with validation
class BankAccount:
    def __init__(self, balance):
        self._balance = balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
    
    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
```

**Benefits:**
- Validate data before storing
- Maintain invariants (rules that must always be true)
- Change internal implementation without breaking external code

---

### 5. Properties: The Pythonic Way

Properties let you use attribute syntax while running code behind the scenes.

#### The `@property` Decorator

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Get temperature in Celsius."""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius with validation."""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit (computed)."""
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature using Fahrenheit."""
        self.celsius = (value - 32) * 5/9  # Uses celsius setter!

# Usage looks like attributes!
temp = Temperature(25)
print(temp.celsius)      # 25
print(temp.fahrenheit)   # 77.0

temp.fahrenheit = 32     # Sets via fahrenheit
print(temp.celsius)      # 0.0

temp.celsius = -300      # ValueError: Temperature below absolute zero!
```

**Benefits of Properties:**
- **Clean syntax**: `obj.attribute` instead of `obj.get_attribute()`
- **Validation**: Control what values are allowed
- **Computed attributes**: Calculate on-the-fly
- **Backward compatibility**: Start with simple attribute, add logic later

**When to Use:**
- Validation needed
- Computed values
- Logging/debugging access
- Maintaining invariants

---

### 6. Magic Methods (Dunder Methods)

Methods with double underscores (`__method__`) are "magic" - Python calls them automatically in special situations.

#### `__init__`: The Initializer

```python
class Person:
    def __init__(self, name, age):
        """Called when creating: Person("Alice", 30)"""
        self.name = name
        self.age = age
```

**Not a Constructor!** (Technically `__new__` is, but you rarely use it)
- Called after object is created
- Initializes instance attributes
- Can take any parameters

#### `__str__`: Human-Readable String

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __str__(self):
        """Called by str() and print()."""
        return f"{self.title} by {self.author}"

book = Book("1984", "George Orwell")
print(book)  # 1984 by George Orwell
```

#### `__repr__`: Developer-Friendly Representation

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __repr__(self):
        """Called by repr() and in interactive shell."""
        return f"Point(x={self.x}, y={self.y})"

p = Point(3, 4)
print(repr(p))  # Point(x=3, y=4)
p               # In shell: Point(x=3, y=4)
```

**Difference:**
- `__str__`: For end users (readable, friendly)
- `__repr__`: For developers (unambiguous, ideally copy-pasteable to recreate object)

**Best Practice:**
- Always implement `__repr__`
- Implement `__str__` if user-facing output differs
- If only `__repr__` exists, Python uses it for `str()` too

#### Common Magic Methods

```python
class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False
    
    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"{status} {self.title}"
    
    def __repr__(self):
        return f"Task(title={self.title!r}, completed={self.completed})"
    
    def __eq__(self, other):
        """Compare tasks for equality."""
        if not isinstance(other, Task):
            return False
        return self.title == other.title
    
    def __hash__(self):
        """Make task hashable (for sets/dicts)."""
        return hash(self.title)

# Usage
t1 = Task("Buy milk")
t2 = Task("Buy milk")
print(t1 == t2)  # True (same title)
print(t1 is t2)  # False (different objects)

# Can use in sets because hashable
tasks = {t1, t2}  # Only one task (equal items)
```

---

### 7. Instance Methods vs Class Methods vs Static Methods

#### Instance Methods

Most common. Operate on a specific instance.

```python
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):  # Instance method
        print(f"{self.name} says Woof!")

dog = Dog("Rex")
dog.bark()  # Rex says Woof!
```

#### Class Methods

Operate on the class itself, not instances. Use `@classmethod` decorator.

```python
class Dog:
    species = "Canis familiaris"  # Class attribute
    
    def __init__(self, name):
        self.name = name
    
    @classmethod
    def get_species(cls):
        """Access class attributes."""
        return cls.species
    
    @classmethod
    def from_string(cls, dog_string):
        """Alternative constructor."""
        name = dog_string.split("-")[0]
        return cls(name)  # Create instance of class

# Usage
print(Dog.get_species())  # Canis familiaris

dog = Dog.from_string("Rex-3-years")
print(dog.name)  # Rex
```

**Use Cases:**
- Alternative constructors
- Factory methods
- Accessing/modifying class state

#### Static Methods

Don't access instance or class. Use `@staticmethod` decorator.

```python
class MathUtils:
    @staticmethod
    def is_even(n):
        """Utility function - doesn't need instance or class."""
        return n % 2 == 0
    
    @staticmethod
    def factorial(n):
        if n <= 1:
            return 1
        return n * MathUtils.factorial(n - 1)

# Usage - can call without instance
print(MathUtils.is_even(4))  # True
print(MathUtils.factorial(5))  # 120
```

**Use Cases:**
- Utility functions related to the class
- Functions that don't need instance/class data
- Organizational purposes (namespace)

**Summary:**

| Method Type | First Parameter | Access To | When to Use |
|-------------|----------------|-----------|-------------|
| Instance | `self` | Instance data | Most common, operate on object |
| Class | `cls` | Class data | Alternative constructors, class state |
| Static | None | Neither | Utility functions, logical grouping |

---

### 8. Class Attributes vs Instance Attributes

```python
class Employee:
    company = "TechCorp"  # Class attribute (shared)
    count = 0             # Class attribute
    
    def __init__(self, name):
        self.name = name  # Instance attribute (unique)
        Employee.count += 1

e1 = Employee("Alice")
e2 = Employee("Bob")

print(e1.name)     # Alice (instance)
print(e2.name)     # Bob (instance)
print(e1.company)  # TechCorp (shared)
print(e2.company)  # TechCorp (shared)
print(Employee.count)  # 2

# Modifying class attribute affects all instances
Employee.company = "NewCorp"
print(e1.company)  # NewCorp
print(e2.company)  # NewCorp

# But assigning to instance creates instance attribute!
e1.company = "E1 Corp"
print(e1.company)  # E1 Corp (instance attribute shadows class)
print(e2.company)  # NewCorp (still uses class attribute)
```

**Key Differences:**
- **Class attributes**: Defined in class body, shared by all instances
- **Instance attributes**: Defined in `__init__`, unique to each instance
- Instance attribute lookup: Check instance first, then class, then parent classes

---

## 💡 Key Principles to Remember

1. **Encapsulation**: Bundle data and methods together
2. **Information Hiding**: Use properties and methods to control access
3. **Single Responsibility**: A class should have one clear purpose
4. **Validate Data**: Use properties and methods to ensure valid state
5. **Magic Methods**: Make your objects behave naturally
6. **Choose the Right Method Type**: Instance (default), class (alternatives), static (utilities)

---

## 🔨 Today's Project: Build a Task Class

You'll create a `Task` class that demonstrates everything you learned:

**Requirements:**
1. Task has title, description, and status
2. Title is required and cannot be empty
3. Description is optional
4. Status is one of: "pending", "in_progress", "completed"
5. Tasks can be marked complete
6. Tasks have proper string representations
7. Tasks can be compared for equality
8. All attributes are properly encapsulated

---

## 📝 Learning Path for Today

1. **Read this lesson** (1.5 hours)
2. **Study examples** in `examples/` folder (30 minutes)
3. **Complete exercises** in `exercises/` folder (1.5 hours)
4. **Run tests** to verify your solution (30 minutes)
5. **Compare with solutions** in `solutions/` folder (30 minutes)
6. **Experiment and break things** (30 minutes)

---

## ✅ Success Criteria

By end of day, you should:
- [ ] Understand what classes and objects are
- [ ] Know when to use `@property`
- [ ] Implement `__init__`, `__str__`, `__repr__` correctly
- [ ] Understand `self` deeply
- [ ] Know difference between instance/class/static methods
- [ ] Have a working, tested Task class
- [ ] Be able to explain your design choices

---

## 🚀 Ready to Code?

1. Study the examples in `examples/basic_class.py`
2. Complete the exercises in `exercises/task.py`
3. Run tests: `pytest tests/test_task.py`
4. Iterate until all tests pass!

**Remember:** Type every character yourself. Don't copy-paste. Muscle memory matters!

Let's build! 🎉

