"""
Day 1 Examples: Basic Class Concepts

Study these examples carefully. Run this file and experiment!
Try modifying values, breaking things, and understanding why.
"""


# ============================================================================
# Example 1: Simple Class Definition
# ============================================================================

class Task:
    """A simple task with a title."""
    
    def __init__(self, title):
        """Initialize a task with a title."""
        self.title = title
    
    def display(self):
        """Display the task."""
        print(f"Task: {self.title}")


def example_1_basic_class():
    """Demonstrates creating and using objects."""
    print("\n=== Example 1: Basic Class ===")
    
    # Create two separate task instances
    task1 = Task("Write documentation")
    task2 = Task("Review pull request")
    
    # Each instance has its own data
    task1.display()
    task2.display()
    
    # Access attributes directly
    print(f"Task 1 title: {task1.title}")
    print(f"Task 2 title: {task2.title}")
    
    # Different objects, even with same data
    task3 = Task("Write documentation")
    print(f"task1 == task3? {task1 == task3}")  # False! Different objects
    print(f"task1 is task3? {task1 is task3}")  # False!


# ============================================================================
# Example 2: Understanding self
# ============================================================================

class Counter:
    """Demonstrates how self works."""
    
    def __init__(self, start=0):
        self.count = start  # self.count is THIS instance's count
    
    def increment(self):
        self.count += 1
        print(f"Count is now: {self.count}")
    
    def reset(self):
        self.count = 0
    
    def get_count(self):
        return self.count


def example_2_self():
    """Demonstrates that each instance has independent data."""
    print("\n=== Example 2: Understanding self ===")
    
    counter1 = Counter()
    counter2 = Counter(100)
    
    print("Incrementing counter1...")
    counter1.increment()
    counter1.increment()
    counter1.increment()
    
    print("\nIncrementing counter2...")
    counter2.increment()
    
    print(f"\nCounter1: {counter1.get_count()}")  # 3
    print(f"Counter2: {counter2.get_count()}")    # 101
    
    # They're completely independent!


# ============================================================================
# Example 3: Encapsulation with Properties
# ============================================================================

class BankAccount:
    """Demonstrates encapsulation and validation."""
    
    def __init__(self, initial_balance=0):
        # Use property setter for validation
        self.balance = initial_balance
    
    @property
    def balance(self):
        """Get the current balance."""
        return self._balance
    
    @balance.setter
    def balance(self, value):
        """Set balance with validation."""
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value
    
    def deposit(self, amount):
        """Deposit money into account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        print(f"Deposited ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        """Withdraw money from account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        print(f"Withdrew ${amount}. New balance: ${self.balance}")


def example_3_encapsulation():
    """Demonstrates why encapsulation matters."""
    print("\n=== Example 3: Encapsulation ===")
    
    account = BankAccount(1000)
    print(f"Initial balance: ${account.balance}")
    
    account.deposit(500)
    account.withdraw(200)
    
    # Try invalid operations
    try:
        account.deposit(-100)
    except ValueError as e:
        print(f"Error: {e}")
    
    try:
        account.withdraw(2000)
    except ValueError as e:
        print(f"Error: {e}")
    
    try:
        account.balance = -500  # Try to set negative balance
    except ValueError as e:
        print(f"Error: {e}")


# ============================================================================
# Example 4: Properties for Computed Values
# ============================================================================

class Rectangle:
    """Demonstrates computed properties."""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    @property
    def area(self):
        """Compute area on the fly."""
        return self.width * self.height
    
    @property
    def perimeter(self):
        """Compute perimeter on the fly."""
        return 2 * (self.width + self.height)
    
    @property
    def is_square(self):
        """Check if rectangle is a square."""
        return self.width == self.height


def example_4_computed_properties():
    """Demonstrates computed properties."""
    print("\n=== Example 4: Computed Properties ===")
    
    rect = Rectangle(5, 10)
    
    # Access like attributes, but computed each time
    print(f"Width: {rect.width}")
    print(f"Height: {rect.height}")
    print(f"Area: {rect.area}")
    print(f"Perimeter: {rect.perimeter}")
    print(f"Is square? {rect.is_square}")
    
    # Change dimensions
    rect.width = 10
    print(f"\nAfter changing width to 10:")
    print(f"Area: {rect.area}")  # Automatically updated!
    print(f"Is square? {rect.is_square}")


# ============================================================================
# Example 5: Magic Methods
# ============================================================================

class Point:
    """Demonstrates magic methods."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """For print() and str() - user-friendly."""
        return f"({self.x}, {self.y})"
    
    def __repr__(self):
        """For repr() and debugging - unambiguous."""
        return f"Point(x={self.x}, y={self.y})"
    
    def __eq__(self, other):
        """For == comparison."""
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
    
    def __add__(self, other):
        """For + operator."""
        return Point(self.x + other.x, self.y + other.y)


def example_5_magic_methods():
    """Demonstrates magic methods in action."""
    print("\n=== Example 5: Magic Methods ===")
    
    p1 = Point(3, 4)
    p2 = Point(1, 2)
    p3 = Point(3, 4)
    
    # __str__ used by print
    print(f"Point 1: {p1}")
    print(f"Point 2: {p2}")
    
    # __repr__ used in lists and debugging
    print(f"Point list: {[p1, p2]}")
    
    # __eq__ used for comparison
    print(f"p1 == p2? {p1 == p2}")  # False
    print(f"p1 == p3? {p1 == p3}")  # True
    
    # __add__ used for addition
    p4 = p1 + p2
    print(f"p1 + p2 = {p4}")


# ============================================================================
# Example 6: Instance vs Class vs Static Methods
# ============================================================================

class Employee:
    """Demonstrates different method types."""
    
    company_name = "TechCorp"  # Class attribute
    employee_count = 0         # Class attribute
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1
    
    # Instance method - most common
    def give_raise(self, amount):
        """Operate on specific instance."""
        self.salary += amount
        print(f"{self.name}'s new salary: ${self.salary}")
    
    # Class method - works with class, not instance
    @classmethod
    def from_string(cls, employee_string):
        """Alternative constructor from string 'Name-Salary'."""
        name, salary = employee_string.split("-")
        return cls(name, int(salary))
    
    @classmethod
    def get_employee_count(cls):
        """Access class attributes."""
        return cls.employee_count
    
    # Static method - utility function
    @staticmethod
    def is_valid_salary(salary):
        """Validate salary - doesn't need instance or class."""
        return salary > 0 and salary < 1000000


def example_6_method_types():
    """Demonstrates instance, class, and static methods."""
    print("\n=== Example 6: Method Types ===")
    
    # Regular instantiation
    emp1 = Employee("Alice", 50000)
    
    # Class method as alternative constructor
    emp2 = Employee.from_string("Bob-60000")
    
    print(f"Employee 1: {emp1.name}, ${emp1.salary}")
    print(f"Employee 2: {emp2.name}, ${emp2.salary}")
    
    # Instance method
    emp1.give_raise(5000)
    
    # Class method
    print(f"Total employees: {Employee.get_employee_count()}")
    
    # Static method - can call on class or instance
    print(f"Is 75000 valid? {Employee.is_valid_salary(75000)}")
    print(f"Is -1000 valid? {Employee.is_valid_salary(-1000)}")


# ============================================================================
# Example 7: Class vs Instance Attributes
# ============================================================================

class Dog:
    """Demonstrates class vs instance attributes."""
    
    species = "Canis familiaris"  # Class attribute (shared)
    
    def __init__(self, name, age):
        self.name = name  # Instance attribute (unique)
        self.age = age    # Instance attribute (unique)
    
    def description(self):
        return f"{self.name} is {self.age} years old"
    
    @classmethod
    def get_species(cls):
        return cls.species


def example_7_attributes():
    """Demonstrates class vs instance attributes."""
    print("\n=== Example 7: Class vs Instance Attributes ===")
    
    dog1 = Dog("Buddy", 3)
    dog2 = Dog("Max", 5)
    
    # Instance attributes are unique
    print(f"Dog 1: {dog1.description()}")
    print(f"Dog 2: {dog2.description()}")
    
    # Class attribute is shared
    print(f"Dog 1 species: {dog1.species}")
    print(f"Dog 2 species: {dog2.species}")
    
    # Modify class attribute
    Dog.species = "Canis lupus familiaris"
    print(f"\nAfter changing class attribute:")
    print(f"Dog 1 species: {dog1.species}")
    print(f"Dog 2 species: {dog2.species}")
    
    # But if you assign to instance, it creates instance attribute!
    dog1.species = "Special Dog"
    print(f"\nAfter assigning to dog1.species:")
    print(f"Dog 1 species: {dog1.species}")  # Instance attribute
    print(f"Dog 2 species: {dog2.species}")  # Still class attribute


# ============================================================================
# Main: Run all examples
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("DAY 1 EXAMPLES: Object-Oriented Programming Fundamentals")
    print("=" * 70)
    
    example_1_basic_class()
    example_2_self()
    example_3_encapsulation()
    example_4_computed_properties()
    example_5_magic_methods()
    example_6_method_types()
    example_7_attributes()
    
    print("\n" + "=" * 70)
    print("Study complete! Now try breaking things:")
    print("  - Modify values and see what happens")
    print("  - Remove validation and see why it's needed")
    print("  - Add your own examples")
    print("=" * 70)

