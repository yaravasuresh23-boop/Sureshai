import os
from datetime import datetime


def execute_command(text):
    text = text.lower()

    if text == "time":
        return f"The time is {datetime.now().strftime('%H:%M')}"

    elif "open chrome" in text:
        os.system("start chrome")
        return "Opening Chrome..."

    elif "open notepad" in text:
        os.system("start notepad")
        return "Opening Notepad..."

    elif "open youtube" in text:
        os.system("start https://youtube.com")
        return "Opening YouTube..."

    return None