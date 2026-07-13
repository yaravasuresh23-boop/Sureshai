import os
import subprocess

def open_app(text):

    text = text.lower()

    # ---------------- OPEN APPS ----------------
    if "open notepad" in text:
        os.system("notepad")
        return "Opening Notepad."

    elif "open calculator" in text:
        os.system("calc")
        return "Opening Calculator."

    elif "open chrome" in text:
        os.system("start chrome")
        return "Opening Chrome."

    elif "open vs code" in text or "open vscode" in text:
        subprocess.Popen(["code"])
        return "Opening VS Code."

    # ---------------- FILE SYSTEM ----------------
    elif "create folder" in text:
        name = (
            text.replace("create a folder called", "")
                .replace("create folder called", "")
                .replace("create folder", "")
                .strip()
        )

        if not name:
            return "Folder name missing."

        os.makedirs(name, exist_ok=True)
        return f"Folder '{name}' created."

    return None