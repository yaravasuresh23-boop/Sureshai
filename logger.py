import os
from datetime import datetime

# Create the data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

LOG_FILE = os.path.join("data", "logs.txt")


def log(role, message):
    """Write log messages to data/logs.txt"""
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] [{role}] {message}\n")