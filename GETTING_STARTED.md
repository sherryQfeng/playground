# Getting Started - 14-Day Python Course

Welcome to your Python mastery journey! This guide will help you set up and begin.

## Prerequisites

Before you start, ensure you have:

- [ ] Python 3.8 or higher installed
- [ ] A code editor (VS Code, PyCharm, or similar)
- [ ] Terminal/command line access
- [ ] Basic Python syntax knowledge (variables, loops, functions)
- [ ] Enthusiasm to learn! 🚀

## Quick Setup (5 minutes)

### 1. Verify Python Installation

```bash
python --version
# or
python3 --version

# Should show Python 3.8 or higher
```

### 2. Navigate to Course Directory

```bash
cd /Users/qianfeng/Documents/playground
```

### 3. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# You should see (venv) in your terminal prompt
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Verify Installation

```bash
pytest --version
python -c "import pytest; print('✓ All dependencies installed!')"
```

## Project Structure

```
playground/
├── GETTING_STARTED.md        ← You are here
├── COURSE_ROADMAP.md          ← Detailed 14-day curriculum
├── SKILLS_MATRIX.md           ← All skills you'll master
├── PYTHON_COURSE_OVERVIEW.md  ← Course introduction
├── requirements.txt           ← Python dependencies
│
├── day_01/                    ← Start here!
│   ├── README.md
│   ├── DAY_01_LESSON.md
│   ├── examples/
│   ├── exercises/
│   ├── tests/
│   └── solutions/
│
├── day_02/                    ← Coming next
├── day_03/
└── ... (through day_14)
```

## How to Use This Course

### Daily Workflow

Each day follows this structure:

```
1. Read Lesson (1.5-2 hours)
   └── Understand concepts deeply
   
2. Study Examples (30 min)
   └── Run code, experiment, break things
   
3. Complete Exercise (1.5-2 hours)
   └── Type everything yourself!
   
4. Run Tests (30 min)
   └── Iterate until all pass
   
5. Compare Solution (30 min)
   └── Learn different approaches
   
6. Experiment (30 min - ongoing)
   └── Go beyond requirements
```

### Learning Principles

#### 1. **Type Everything Yourself**
Don't copy-paste! Muscle memory and typos teach you.

```bash
# BAD: Copy-paste from solution
# GOOD: Type line by line, fix errors, learn
```

#### 2. **Understand Before Moving On**
Don't rush. Foundations matter more than speed.

```python
# If you don't understand something, stop and experiment:
class Example:
    def method(self):
        pass

# What happens if I remove self?
# What happens if I call method() without instance?
# Break it and learn!
```

#### 3. **Use Tests as Learning Tools**

```bash
# Run one test at a time
pytest tests/test_task.py::test_create_task_with_title_only -v

# Read test failures carefully - they teach you!
```

#### 4. **Document Your Learning**
Keep a journal. Write in your own words.

```markdown
# My Learning Journal

## Day 1 - OOP Fundamentals

### Key Insights:
- Properties are getters/setters with clean syntax
- __str__ is for users, __repr__ for developers
- self is just a convention (could be named anything!)

### Challenges:
- Forgot to use _title instead of title in setter (infinite recursion!)
- Learned: private attributes by convention

### Questions:
- When should I use class vs static method?
- How do decorators work internally?
```

## Your First Day

### Step 1: Read Course Overview

```bash
# Get the big picture first
open COURSE_ROADMAP.md
```

Understand what you're building and why.

### Step 2: Start Day 1

```bash
cd day_01
open README.md
```

Follow the Day 1 README carefully.

### Step 3: Read the Lesson

```bash
open DAY_01_LESSON.md
```

Take 1.5 hours. Don't rush. Take notes.

### Step 4: Study Examples

```bash
cd examples
python basic_class.py
```

Modify the code. See what breaks. Learn from errors.

### Step 5: Complete Exercise

```bash
cd ../exercises
# Open task.py in your editor
# Implement the Task class
```

**Remember:** Type every character yourself!

### Step 6: Test Your Work

```bash
cd ..
pytest tests/test_task.py -v
```

Fix errors, iterate, succeed!

### Step 7: Check Solution

```bash
cd solutions
# Open task_solution.py
# Compare your approach
```

Only after completing your own version!

## Common Setup Issues

### Issue: "python: command not found"

**Solution:** You might need to use `python3`:
```bash
python3 --version
python3 -m venv venv
```

### Issue: "Permission denied" when activating venv

**Solution:** 
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

### Issue: "pip: command not found"

**Solution:**
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Issue: Tests fail with import errors

**Solution:** Make sure you're in the correct directory:
```bash
pwd  # Should show .../playground/day_01
pytest tests/test_task.py
```

### Issue: Virtual environment not activating

**Solution:**
```bash
# Deactivate first if needed
deactivate

# Recreate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Editor Setup (VS Code)

### Recommended Extensions

1. **Python** (Microsoft) - Python support
2. **Pylance** - Fast IntelliSense
3. **Python Test Explorer** - Visual test running
4. **Black Formatter** - Code formatting
5. **Better Comments** - Highlight TODOs

### Settings

Create `.vscode/settings.json`:

```json
{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "python.testing.pytestEnabled": true,
    "python.testing.unittestEnabled": false,
    "editor.formatOnSave": true,
    "python.analysis.typeCheckingMode": "basic"
}
```

## Git Setup (Optional but Recommended)

Track your progress:

```bash
# Initialize git (if not already)
git init

# Create .gitignore
cat > .gitignore << EOF
venv/
__pycache__/
*.pyc
.pytest_cache/
.mypy_cache/
*.egg-info/
.DS_Store
.vscode/
*.log
EOF

# Initial commit
git add .
git commit -m "Initial commit - Starting Python course"

# Commit after each day
git add day_01/
git commit -m "Complete Day 1 - OOP Fundamentals"
```

## Daily Checklist Template

Use this each day:

```markdown
# Day X Checklist

## Morning
- [ ] Review yesterday's concepts (15 min)
- [ ] Read today's lesson (1.5 hours)
- [ ] Study examples (30 min)

## Afternoon
- [ ] Complete exercises (1.5 hours)
- [ ] Run all tests until passing (30 min)
- [ ] Compare with solution (30 min)

## Evening
- [ ] Experiment and extend (30 min)
- [ ] Document learnings in journal
- [ ] Preview tomorrow's topic

## Notes
- What I learned:
- What challenged me:
- What to review tomorrow:
```

## Getting Help

### Before Asking

1. Read error messages carefully
2. Use print() debugging
3. Re-read the lesson
4. Check the examples
5. Run tests one at a time
6. Search Python docs

### Resources

- **Python Docs:** https://docs.python.org/3/
- **Real Python:** https://realpython.com/
- **Stack Overflow:** https://stackoverflow.com/questions/tagged/python
- **Python Discord:** https://pythondiscord.com/

### In This Course

- Each day's README has troubleshooting
- Solutions include detailed explanations
- Examples are heavily commented

## Success Tips

### 1. Time Management
Block 3-4 hours per day. Consistency beats intensity.

### 2. Active Learning
Don't just read - type, experiment, break things.

### 3. Take Breaks
Pomodoro: 25 minutes focus, 5 minutes break.

### 4. Sleep On It
Your brain consolidates learning while sleeping.

### 5. Teach Someone
Explain concepts to rubber duck, friend, or blog.

### 6. Build Beyond
After each day, extend the exercise with your own ideas.

## What You'll Build

By Day 14, you'll have built a **production-ready Task Management System**:

- ✅ Object-oriented architecture
- ✅ Database persistence (SQLite)
- ✅ CLI interface with rich output
- ✅ Comprehensive test suite (>80% coverage)
- ✅ Type hints throughout
- ✅ Proper error handling
- ✅ Professional documentation
- ✅ Clean, maintainable code

More importantly, you'll understand **why** every design decision was made.

## Motivation

> "I'm not a great programmer; I'm just a good programmer with great habits."
> — Kent Beck

You're not just learning Python. You're building **habits** that will make you a professional developer.

### Why This Matters

- ✅ **AI can generate code**, but YOU need to:
  - Understand what it's doing
  - Know if it's good code
  - Debug when it breaks
  - Make architectural decisions
  - Review and improve it

- ✅ **These foundations** enable you to:
  - Use AI as a tool, not a crutch
  - Write robust, maintainable software
  - Collaborate with other developers
  - Learn new frameworks quickly
  - Make informed technical decisions

## Ready to Begin?

```bash
# Activate your virtual environment
source venv/bin/activate

# Navigate to Day 1
cd day_01

# Open the README
open README.md

# Start learning!
```

---

**Remember:** The goal isn't to finish fast. The goal is to understand deeply and build solid foundations.

You've got this! 🚀

Let's build something amazing together.

