# Complete Python Skills Roadmap - 14 Days

## Advanced Python Skills Integrated Into Your Learning Journey

### Core Skill Categories

#### 1. **Object-Oriented Programming (OOP)**
- Classes, objects, and encapsulation
- Inheritance and polymorphism
- Abstract base classes (ABC)
- Multiple inheritance and MRO (Method Resolution Order)
- Magic/dunder methods (`__init__`, `__str__`, `__repr__`, `__eq__`, etc.)
- Properties and descriptors
- Class methods and static methods
- Data classes (@dataclass)

#### 2. **Advanced Python Language Features**
- **Decorators** (function and class decorators)
- **Context managers** (`with` statement, `__enter__`/`__exit__`)
- **Generators and iterators** (yield, `__iter__`, `__next__`)
- **Comprehensions** (list, dict, set, generator expressions)
- **Type hints and annotations** (PEP 484, mypy)
- **First-class functions** and closures
- **Lambda functions** and functional programming
- **Unpacking and destructuring** (*, **, pattern matching in 3.10+)

#### 3. **Design Patterns & Architecture**
- **SOLID principles** (Single Responsibility, Open/Closed, Liskov, Interface Segregation, Dependency Inversion)
- **Creational patterns**: Factory, Builder, Singleton
- **Structural patterns**: Adapter, Decorator, Facade
- **Behavioral patterns**: Strategy, Observer, Command
- **Dependency injection**
- **Repository pattern**
- **MVC/MVT architecture**

#### 4. **Data Structures & Collections**
- Built-in collections (list, dict, set, tuple)
- `collections` module:
  - `namedtuple` - lightweight object types
  - `defaultdict` - dictionaries with default values
  - `Counter` - counting hashable objects
  - `deque` - double-ended queue
  - `OrderedDict` - ordered dictionaries
- `dataclasses` for data containers
- `Enum` for enumerations
- Custom data structures

#### 5. **Error Handling & Exceptions**
- Try/except/else/finally blocks
- Custom exception classes
- Exception hierarchies
- Context managers for cleanup
- Logging best practices
- Assertions and validation
- Defensive programming

#### 6. **File I/O & Data Persistence**
- File handling with context managers
- JSON serialization/deserialization
- CSV reading and writing
- Working with databases:
  - SQLite basics
  - SQL fundamentals
  - ORMs (SQLAlchemy)
- Pickle and object serialization
- Configuration files (YAML, TOML, INI)

#### 7. **Testing & Quality Assurance**
- **pytest** framework
- Unit testing principles
- Integration testing
- Test fixtures and parametrization
- Mocking and patching
- Test-driven development (TDD)
- Code coverage
- **Type checking** with mypy
- **Linting** with pylint/flake8
- **Formatting** with black/autopep8

#### 8. **Concurrency & Async Programming**
- Threading basics
- Multiprocessing
- Async/await syntax
- asyncio fundamentals
- When to use sync vs async
- Race conditions and locks

#### 9. **Package Management & Project Structure**
- Virtual environments (venv, virtualenv)
- Requirements.txt and dependency management
- Project structure best practices
- `__init__.py` and packages
- Relative vs absolute imports
- Entry points and CLI tools

#### 10. **Code Organization & Clean Code**
- Module organization
- Function composition
- DRY principle (Don't Repeat Yourself)
- YAGNI (You Aren't Gonna Need It)
- Naming conventions (PEP 8)
- Documentation (docstrings, comments)
- Code smells and refactoring

---

## 14-Day Detailed Curriculum

### **Week 1: Foundations & Core OOP**

#### **Day 1: OOP Fundamentals**
**Theory (1.5 hours):**
- Classes and objects
- Encapsulation and information hiding
- Instance vs class vs static methods
- Properties and getters/setters

**Advanced Skills:**
- `@property` decorator
- `__init__` and object lifecycle
- `__str__` and `__repr__` magic methods
- Private attributes (name mangling)

**Practice Project:** Build a `Task` class with proper encapsulation
- Create Task with title, description, status
- Implement validation using properties
- Add string representation methods
- Write unit tests for your class

---

#### **Day 2: Inheritance & Polymorphism**
**Theory (1.5 hours):**
- Inheritance basics
- Method overriding
- `super()` and parent class interaction
- Polymorphism and duck typing
- Abstract base classes (ABC)

**Advanced Skills:**
- Abstract methods with `@abstractmethod`
- Multiple inheritance and MRO
- `isinstance()` and `issubclass()`
- Protocol classes (structural subtyping)

**Practice Project:** Create a task hierarchy
- Abstract `BaseTask` class
- Specialized tasks: `SimpleTask`, `RecurringTask`, `PriorityTask`
- Implement polymorphic behavior
- Understand when to use inheritance vs composition

---

#### **Day 3: Magic Methods & Special Protocols**
**Theory (1.5 hours):**
- Dunder methods overview
- Operator overloading
- Container protocols
- Context managers

**Advanced Skills:**
- `__eq__`, `__lt__`, `__hash__` for comparisons
- `__len__`, `__getitem__`, `__setitem__` for containers
- `__enter__`, `__exit__` for context managers
- `__call__` for callable objects
- `__iter__` and `__next__` for iterators

**Practice Project:** Enhance your Task class
- Make tasks comparable (sort by priority/date)
- Create a `TaskCollection` with container protocol
- Build a context manager for task transactions
- Implement iterator protocol for task lists

---

#### **Day 4: Decorators & Advanced Functions**
**Theory (1.5 hours):**
- Functions as first-class objects
- Closures and scope
- Function decorators
- Class decorators
- Parameterized decorators

**Advanced Skills:**
- `@staticmethod`, `@classmethod`, `@property`
- Writing custom decorators
- `functools.wraps` for proper decoration
- Decorator chaining
- Lambda functions and functional programming

**Practice Project:** Add functionality with decorators
- Create `@validate_task` decorator for input validation
- Build `@log_action` decorator for auditing
- Implement `@retry` decorator for error handling
- Create `@timed` decorator for performance monitoring

---

### **Week 2: System Design & Production Code**

#### **Day 5: SOLID Principles**
**Theory (2 hours):**
- Single Responsibility Principle (SRP)
- Open/Closed Principle (OCP)
- Liskov Substitution Principle (LSP)
- Interface Segregation Principle (ISP)
- Dependency Inversion Principle (DIP)

**Advanced Skills:**
- Identifying code smells
- Refactoring techniques
- Dependency injection
- Interface design with ABC

**Practice Project:** Refactor your task system
- Split classes by responsibility
- Create abstract interfaces
- Inject dependencies instead of hardcoding
- Make system extensible without modification

---

#### **Day 6: Design Patterns I**
**Theory (1.5 hours):**
- Factory pattern
- Builder pattern
- Repository pattern
- Strategy pattern

**Advanced Skills:**
- When to use each pattern
- Pattern combinations
- Anti-patterns to avoid
- Type hints for better interfaces

**Practice Project:** Implement patterns in task system
- `TaskFactory` for creating different task types
- `TaskRepository` for data access abstraction
- `TaskValidationStrategy` for different validation rules
- Add comprehensive type hints

---

#### **Day 7: Data Persistence & Database Design**
**Theory (2 hours):**
- Relational database concepts
- SQL fundamentals (CRUD operations)
- Database normalization
- SQLite in Python
- ORM concepts

**Advanced Skills:**
- Context managers for database connections
- Connection pooling
- Transactions and ACID properties
- Using SQLAlchemy ORM
- Migration strategies

**Practice Project:** Add database layer
- Design database schema for tasks
- Implement `TaskRepository` with SQLite
- Use context managers for connections
- Write data access tests

---

#### **Day 8: Error Handling & Logging**
**Theory (1.5 hours):**
- Exception hierarchy
- Custom exceptions
- Error handling best practices
- Logging framework

**Advanced Skills:**
- Creating exception hierarchies
- `try`/`except`/`else`/`finally` patterns
- Context managers for cleanup
- Logging levels and configuration
- Structured logging

**Practice Project:** Robust error handling
- Create custom exceptions (`TaskNotFoundError`, `ValidationError`)
- Add comprehensive error handling
- Implement logging throughout application
- Write tests for error cases

---

#### **Day 9: Testing Strategies**
**Theory (2 hours):**
- Testing pyramid
- Unit vs integration vs e2e tests
- Test-driven development (TDD)
- pytest framework

**Advanced Skills:**
- Test fixtures and setup/teardown
- Parametrized tests
- Mocking and patching
- Test coverage analysis
- Testing async code

**Practice Project:** Comprehensive test suite
- Write unit tests for all classes
- Create integration tests for workflows
- Use fixtures for test data
- Mock database for fast tests
- Achieve >80% code coverage

---

#### **Day 10: Advanced Collections & Data Structures**
**Theory (1.5 hours):**
- collections module deep dive
- dataclasses
- Enums
- Type hints with generics

**Advanced Skills:**
- `namedtuple` vs `dataclass`
- `defaultdict` and `Counter` use cases
- `deque` for efficient queues
- `Enum` for constants
- Generic types with `TypeVar`

**Practice Project:** Enhance data structures
- Use `@dataclass` for task definitions
- Create `TaskStatus` enum
- Implement `TaskQueue` with `deque`
- Use `Counter` for task statistics
- Add generic type hints

---

#### **Day 11: CLI & User Interface**
**Theory (1.5 hours):**
- Command-line argument parsing
- `argparse` vs `click` vs `typer`
- Input validation
- Output formatting

**Advanced Skills:**
- Subcommands and command groups
- Rich terminal output (colors, tables)
- Interactive prompts
- Progress bars
- Configuration files

**Practice Project:** Build CLI interface
- Create commands: add, list, complete, delete
- Add filters and search functionality
- Implement rich output formatting
- Handle user input validation
- Add help documentation

---

#### **Day 12: Async Programming & Concurrency**
**Theory (2 hours):**
- Sync vs async programming
- `async`/`await` syntax
- asyncio event loop
- Threading and multiprocessing basics

**Advanced Skills:**
- async context managers
- async generators
- Concurrent.futures
- Race conditions and locks
- When to use each approach

**Practice Project:** Add async capabilities
- Implement async task operations
- Add background task processing
- Create async API client (if adding API)
- Handle concurrent task updates

---

#### **Day 13: Code Quality & Documentation**
**Theory (1.5 hours):**
- PEP 8 style guide
- Type checking with mypy
- Linting and formatting
- Documentation standards

**Advanced Skills:**
- Docstring formats (Google, NumPy, Sphinx)
- Type hints for complex types
- Configuring linters (pylint, flake8)
- Pre-commit hooks
- Generating documentation

**Practice Project:** Polish your codebase
- Add comprehensive docstrings
- Run mypy and fix type errors
- Format code with black
- Set up pre-commit hooks
- Generate HTML documentation

---

#### **Day 14: Integration & Best Practices**
**Theory (1.5 hours):**
- Project structure review
- Security considerations
- Performance optimization
- Deployment preparation

**Advanced Skills:**
- Virtual environments and requirements.txt
- Environment variables and secrets
- Performance profiling
- Memory optimization
- Security best practices (SQL injection, input validation)

**Practice Project:** Finalize application
- Organize project structure professionally
- Add configuration management
- Implement security measures
- Profile and optimize bottlenecks
- Create README and documentation
- Prepare for distribution

---

## Daily Workflow Template

### Morning (1.5-2 hours)
1. **Review** (15 min): Yesterday's concepts
2. **Theory** (1 hour): Read and understand new concepts
3. **Examples** (30 min): Study provided code examples

### Afternoon/Evening (2-3 hours)
1. **Coding** (1.5 hours): Implement day's features
2. **Testing** (30 min): Write and run tests
3. **Reflection** (30 min): Document learnings, experiment

### Tips for Success
- **Type everything manually** - resist copy-paste
- **Break things on purpose** - learn from errors
- **Refactor constantly** - apply new knowledge to old code
- **Ask "why"** - understand the reasoning behind patterns
- **Build muscle memory** - repetition creates fluency

---

## Learning Resources by Topic

### Books (Optional but Recommended)
- "Fluent Python" by Luciano Ramalho
- "Python Tricks" by Dan Bader
- "Clean Code in Python" by Mariano Anaya
- "Architecture Patterns with Python" by Harry Percival

### Documentation
- Official Python docs: docs.python.org
- Python Enhancement Proposals (PEPs)
- Real Python tutorials
- Type hints: mypy documentation

### Tools to Install
```bash
pip install pytest pytest-cov black mypy pylint
pip install sqlalchemy click rich
```

---

## Project Milestones

**End of Week 1:** 
- Solid OOP foundation
- Working task classes with tests
- Understanding of decorators and magic methods

**End of Week 2:**
- Production-ready application
- Database persistence
- CLI interface
- Comprehensive tests
- Clean, documented code

---

## Assessment Criteria

By the end, you should be able to:
- [ ] Design classes following SOLID principles
- [ ] Use appropriate design patterns
- [ ] Write comprehensive tests
- [ ] Handle errors gracefully
- [ ] Use advanced Python features effectively
- [ ] Create type-safe, documented code
- [ ] Structure a professional Python project
- [ ] Explain your design decisions

---

## Next Steps

Ready to begin? Start with Day 1!
- Navigate to `/day_01/` folder
- Read `DAY_01_LESSON.md`
- Complete the exercises
- Build incrementally

**Remember:** The goal is not to finish fast, but to understand deeply. Take your time, experiment, and build solid foundations.

