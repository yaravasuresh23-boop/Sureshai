from ai import ask_ai
import re
import os


def clean_code(text):
    """Remove markdown code fences."""
    text = text.replace("```python", "")
    text = text.replace("```", "")
    return text.strip()


def generate_code(task):
    """
    Generate a complete runnable project.
    """

    prompt = f"""
You are a Senior Software Engineer with expertise in Python, Flask, FastAPI, Django, Tkinter, PyQt, Pygame, Streamlit, React, HTML, CSS, JavaScript, SQLAlchemy, SQLite, APIs, and full-stack development.

Create a COMPLETE, PROFESSIONAL, PRODUCTION-READY project.

User Request:
{task}

==================================================
GENERAL RULES
==================================================

1. Return ONLY project files.
2. Every file MUST begin with:

### filename

Example:

### app.py
print("Hello")

### requirements.txt
flask

### README.md
Project description

3. Never use markdown code fences.
4. Never explain anything.
5. Never skip files.
6. Never shorten code.
7. Return FULL file contents.
8. The project must run immediately.
9. Never leave TODO comments.
10. Never leave placeholder code.
11. Never omit imports.
12. Include every required dependency.
13. Generate requirements.txt whenever packages are used.
14. Generate missing folders automatically.
15. Include templates and static folders when required.
16. Every feature requested by the user must work.
17. Never generate incomplete projects.
18. Use clean project structure.
19. Code must be compatible with Python 3.12+.
20. All files must be fully functional.

==================================================
DATABASE RULES
==================================================

If using Flask + SQLAlchemy:

1. Import Flask-SQLAlchemy correctly.

2. Configure SQLite:

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"

3. Create all models BEFORE routes.

4. AFTER every model definition ALWAYS include:

with app.app_context():
    db.create_all()

5. Database tables must be created automatically.

6. User must NEVER manually create tables.

7. Never generate code that causes:

sqlite3.OperationalError: no such table

8. Never require Flask-Migrate.

9. Every INSERT, UPDATE, DELETE and SELECT must work on first run.

10. The application must start successfully using:

python app.py

==================================================
FLASK RULES
==================================================

1. Configure Flask correctly.
2. Include templates folder if HTML is used.
3. Include static folder if CSS or JS is used.
4. All routes must work.
5. No broken links.
6. No missing templates.
7. No missing CSS or JS.

==================================================
WEB RULES
==================================================

If HTML is used:

Generate:

templates/
static/css/
static/js/
static/images/

Use responsive CSS.

==================================================
PYGAME RULES
==================================================

If using pygame:

1. Complete game loop.
2. FPS control.
3. Proper event handling.
4. Quit correctly.
5. No infinite crashes.

==================================================
DESKTOP APP RULES
==================================================

If Tkinter / PyQt / CustomTkinter:

1. Complete GUI.
2. Working buttons.
3. Proper layouts.
4. No missing callbacks.

==================================================
ENTRY FILES
==================================================

Python Console -> main.py
Flask -> app.py
FastAPI -> main.py
Tkinter -> main.py
CustomTkinter -> main.py
PyQt5 -> main.py
PyQt6 -> main.py
Pygame -> main.py
Streamlit -> app.py
Django -> manage.py

==================================================
FINAL VERIFICATION
==================================================

Before returning the project verify:

✓ Every import exists.

✓ No syntax errors.

✓ No runtime errors.

✓ Database initializes automatically.

✓ Tables are created automatically.

✓ No "no such table" errors.

✓ requirements.txt is complete.

✓ Templates exist.

✓ Static files exist.

✓ Project runs successfully on first execution.

==================================================
AFTER ALL FILES RETURN:

### RUN

python app.py

(or the correct command)

### URL

http://127.0.0.1:5000

If browser not required write:

NONE

Return ONLY the project.
"""

    print("Generating project...")

    response = ask_ai(prompt)

    response = clean_code(response)

    print("\n========== AI RESPONSE ==========\n")
    print(response)
    print("\n=================================\n")

    return response