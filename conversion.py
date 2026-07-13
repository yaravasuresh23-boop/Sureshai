import json
import os

FILE_NAME = "conversation.json"


def load_conversation():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def save_conversation(conversation):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(conversation, f, indent=4, ensure_ascii=False)