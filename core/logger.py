from datetime import datetime

def log(action, details=""):
    with open("data/logs.txt", "a", encoding="utf-8") as file:
        file.write(f"{datetime.now()} | {action} | {details}\n")