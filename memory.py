import json
import os

MEMORY_FILE = "memory.json"
CHAT_FILE = "chat.json"


# ---------------- MEMORY ----------------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)


# ---------------- CHAT ----------------
def load_chat():
    if os.path.exists(CHAT_FILE):
        with open(CHAT_FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    return []

def save_chat(chat):
    with open(CHAT_FILE, "w") as f:
        json.dump(chat, f, indent=4)