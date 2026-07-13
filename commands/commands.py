import os
import webbrowser
from datetime import datetime

from personal_memory import load_personal_memory, save_personal_memory


def execute_command(text):
    text = text.lower().strip()

    memory = load_personal_memory()

    # ------------------------
    # MEMORY
    # ------------------------
    if text.startswith("my name is "):
        name = text.replace("my name is ", "").strip()
        memory["name"] = name
        save_personal_memory(memory)
        return f"I'll remember your name is {name}."

    if text in ["what is my name", "tell my name", "call my name"]:
        return memory.get("name", "I don't know your name yet.")

    if text.startswith("remember "):
        item = text.replace("remember ", "").strip()
        memory[item] = True
        save_personal_memory(memory)
        return "I remembered that."

    # ------------------------
    # TIME
    # ------------------------
    if text == "time":
        return datetime.now().strftime("%I:%M:%S %p")

    if text == "date":
        return datetime.now().strftime("%d-%m-%Y")

    if text == "day":
        return datetime.now().strftime("%A")

    # ------------------------
    # APPS
    # ------------------------
    if text == "open notepad":
        os.system("notepad")
        return "Opening Notepad."

    if text == "open calculator":
        os.system("calc")
        return "Opening Calculator."

    if text == "open chrome":
        os.system("start chrome")
        return "Opening Chrome."

    if text in ["open vscode", "open visual studio code"]:
        os.system("code")
        return "Opening VS Code."

    # ------------------------
    # WEBSITES
    # ------------------------
    if text == "open youtube":
        webbrowser.open("https://youtube.com")
        return "Opening YouTube."

    if text == "open google":
        webbrowser.open("https://google.com")
        return "Opening Google."

    if text == "open chatgpt":
        webbrowser.open("https://chat.openai.com")
        return "Opening ChatGPT."

    # ------------------------
    # SEARCH
    # ------------------------
    if text.startswith("search "):
        query = text.replace("search ", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for {query}"

    # ------------------------
    # FILES (SAFE VERSION)
    # ------------------------
    if text.startswith("create file "):
        filename = text.replace("create file ", "").strip()

        # safety: block path traversal
        filename = os.path.basename(filename)

        if not filename.endswith(".txt") and not filename.endswith(".py"):
            filename += ".txt"

        with open(filename, "w") as file:
            file.write("Created by SureshAI")

        return f"{filename} created successfully."

    if text.startswith("read file "):
        filename = text.replace("read file ", "").strip()
        filename = os.path.basename(filename)

        try:
            with open(filename, "r") as file:
                return file.read()
        except FileNotFoundError:
            return "File not found."

    # ------------------------
    # SAFETY FIX (IMPORTANT)
    # ------------------------
    if text == "shutdown computer":
        return "Shutdown blocked for safety. Enable manually in code."

    return None