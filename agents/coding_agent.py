import os
import re
import sys
import time
import subprocess
import threading
import webbrowser
from typing import Optional, List
from commands.code_generator import generate_code
from core.project_validator import validate_project
from commands.create_project import create_project


class CodingAgent:
    """Agent responsible for generating, validating, and running code projects."""

    # ------------------------------------------------------------------ #
    #  Keywords
    # ------------------------------------------------------------------ #
    STARTUP_FILES: List[str] = [
        "app.py", "main.py", "run.py", "server.py", "manage.py",
        "game.py", "snake.py", "launcher.py", "start.py",
        "server.js", "index.js",
    ]

    ACTION_WORDS: List[str] = [
        "create", "build", "generate", "write", "make", "develop",
        "design", "implement", "produce", "construct", "code",
    ]

    CODE_WORDS: List[str] = [
        # General
        "python", "code", "program", "project", "app", "application",
        "software", "website", "web app", "system",
        # Frameworks
        "flask", "django", "fastapi", "tkinter", "gui", "pygame",
        "streamlit", "kivy",
        # APIs
        "api", "rest api", "backend",
        # AI
        "ai", "chatbot", "assistant", "voice assistant",
        "machine learning", "deep learning", "neural network",
        # Utilities
        "calculator", "weather", "todo", "notes", "notepad",
        "password generator", "file manager", "image viewer",
        "music player", "pdf", "qr code", "barcode", "screen recorder",
        "screenshot", "email sender", "web scraper", "file organizer",
        "expense tracker", "currency converter",
        # Websites
        "portfolio", "blog", "ecommerce", "e-commerce", "shopping",
        "restaurant", "news", "social media", "login", "admin panel",
        # Games
        "snake", "tic tac toe", "chess", "flappy bird",
        "space shooter", "game",
        # Business
        "hospital", "banking", "school", "library", "inventory",
        "erp", "management system",
        # Data Science
        "dashboard", "data visualization", "stock predictor",
        "sentiment analysis",
        # Advanced
        "browser", "chrome", "editor", "vs code", "operating system",
        "os", "compiler", "interpreter",
    ]

    REMOVE_WORDS: List[str] = [
        "python", "project", "program", "application", "app",
        "website", "software", "system", "please", "using",
        "with", "for",
    ]

    # ------------------------------------------------------------------ #
    #  Public interface
    # ------------------------------------------------------------------ #

    def can_handle(self, text: str) -> bool:
        """Return True if *text* looks like a code-generation request."""
        text = text.lower()
        has_action = any(word in text for word in self.ACTION_WORDS)
        has_target = any(word in text for word in self.CODE_WORDS)
        return has_action and has_target

    def handle(self, text: str) -> str:
        """Entry point called by the dispatcher."""
        return self.execute(text)

    def execute(self, text: str) -> str:
        """Generate, save, validate, install and run the project."""
        return self.create_project(text)

    # ------------------------------------------------------------------ #
    #  Project name
    # ------------------------------------------------------------------ #

    def extract_project_name(self, text: str) -> str:
        """Derive a clean snake_case project name from the request."""
        text = text.lower()

        pattern = (
            r"(?:create|build|make|generate|develop|design|"
            r"implement|produce|code)\s+(?:a|an)?\s*(.*)"
        )
        match = re.search(pattern, text)
        if not match:
            return "my_project"

        words = [
            w for w in match.group(1).split()
            if w not in self.REMOVE_WORDS
        ]
        if not words:
            return "my_project"

        name = "_".join(words)
        return re.sub(r"[^a-zA-Z0-9_]", "", name)

    # ------------------------------------------------------------------ #
    #  File I/O helpers
    # ------------------------------------------------------------------ #

    @staticmethod
    def write_file(project_path: str, filename: str, lines: List[str]) -> None:
        """Write *lines* to *filename* inside *project_path*, creating
        intermediate directories as needed."""
        path = os.path.join(project_path, filename)
        folder = os.path.dirname(path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines).strip())

        print(f"  ✓ Created: {filename}")

    def save_project_files(self, project_path: str, ai_response: str) -> None:
        """Parse the AI response and persist every file block.

        Expected format::

            ### app.py
            <code>

            ### requirements.txt
            <code>
        """
        current_file: Optional[str] = None
        content: List[str] = []

        for line in ai_response.splitlines():
            if line.startswith("### "):
                if current_file is not None:
                    self.write_file(project_path, current_file, content)
                current_file = line[4:].strip()
                content = []
            elif current_file is not None:
                content.append(line)

        # Flush the last block
        if current_file is not None:
            self.write_file(project_path, current_file, content)

    # ------------------------------------------------------------------ #
    #  Dependency installation
    # ------------------------------------------------------------------ #

    @staticmethod
    def install_requirements(project_path: str) -> None:
        """Install packages listed in *requirements.txt* (if present)."""
        req_file = os.path.join(project_path, "requirements.txt")

        if not os.path.exists(req_file):
            print("  ⚠ No requirements.txt found — skipping.")
            return

        print("  Installing dependencies…")
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", req_file],
                cwd=project_path,
                check=True,
            )
            print("  ✓ Dependencies installed.")
        except subprocess.CalledProcessError as exc:
            print("  ⚠ Dependency installation failed.")
            print(f"    {exc}")

    # ------------------------------------------------------------------ #
    #  Project runner
    # ------------------------------------------------------------------ #

    def run_project(self, project_path: str) -> Optional[str]:
        """Run the generated project automatically."""
        startup = None
        startup_path = None

        # Search recursively for startup files
        for root, dirs, files in os.walk(project_path):
            for filename in self.STARTUP_FILES:
                if filename in files:
                    startup = filename
                    startup_path = os.path.join(root, filename)
                    break
            if startup_path:
                break

        if startup_path is None:
            print("⚠ No startup file found.")
            return None

        print(f"▶ Running {startup_path}")

        is_web = False

        try:
            with open(startup_path, "r", encoding="utf-8") as f:
                code = f.read().lower()

            web_keywords = [
                "flask(",
                "@app.route",
                "app.run(",
                "fastapi(",
                "uvicorn.run",
                "django",
            ]
            is_web = any(word in code for word in web_keywords)
        except Exception:
            pass

        try:
            if startup_path.endswith(".py"):
                subprocess.Popen(
                    [sys.executable, startup_path],
                    cwd=os.path.dirname(startup_path)
                )
            elif startup_path.endswith(".js"):
                subprocess.Popen(
                    ["node", startup_path],
                    cwd=os.path.dirname(startup_path)
                )

            if is_web:
                threading.Timer(
                    2,
                    lambda: webbrowser.open("http://127.0.0.1:5000")
                ).start()

            return startup

        except Exception as e:
            print(e)
            return None

    # ------------------------------------------------------------------ #
    #  Full pipeline
    # ------------------------------------------------------------------ #

    def create_project(self, text: str) -> str:
        """Full pipeline: generate → save → validate → install → run."""
        print("⏳ Generating project…")

        try:
            # ── Prepare paths ───────────────────────────────────────
            base_name = self.extract_project_name(text)
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            project_name = f"{base_name}_{timestamp}"

            projects_folder = os.path.join(os.getcwd(), "Projects")
            os.makedirs(projects_folder, exist_ok=True)

            project_path = os.path.join(projects_folder, project_name)
            os.makedirs(project_path, exist_ok=True)

            # ── Generate code via AI ────────────────────────────────
            ai_response = generate_code(text)

            if not ai_response or not ai_response.strip():
                return "❌ Failed to generate project."

            print("\n========== AI RESPONSE ==========\n")
            print(ai_response)
            print("\n=================================\n")

            # ── Save files ──────────────────────────────────────────
            print("💾 Saving project files…")
            self.save_project_files(project_path, ai_response)

            # ── Validate ────────────────────────────────────────────
            print("🔍 Validating project…")
            validate_project(project_path)

            # ── Install dependencies ────────────────────────────────
            self.install_requirements(project_path)

            # ── Run ─────────────────────────────────────────────────
            print("🚀 Launching project…")
            started = self.run_project(project_path)

            # ── Build result message ────────────────────────────────
            result = [
                "✅ Project created successfully!",
                f"📁 Project Name : {project_name}",
                f"📂 Location     : {project_path}",
            ]

            if started:
                result.append(f"▶  Running       : {started}")
                if started.endswith(".py"):
                    result.append("🌐 Open in browser: http://127.0.0.1:5000")
            else:
                result.append("⚠  No startup file found.")

            return "\n".join(result)

        except Exception as exc:
            return f"❌ Project creation failed.\nError: {exc}"