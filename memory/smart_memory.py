from memory.memory_store import load_memory, save_memory
from datetime import datetime

memory = load_memory()


# ----------------------------
# STORE FACT (SMART)
# ----------------------------
def remember_fact(key, value, category="general"):

    memory.setdefault("facts", [])

    memory["facts"].append({
        "key": key,
        "value": value,
        "category": category,
        "time": str(datetime.now())
    })

    save_memory(memory)


# ----------------------------
# FIND FACT (SMART SEARCH)
# ----------------------------
def recall_fact(query):

    facts = memory.get("facts", [])

    query = query.lower()

    for item in facts:

        if query in item["key"].lower() or query in item["value"].lower():
            return item["value"]

    return None


# ----------------------------
# SIMPLE KEY-VALUE MEMORY
# ----------------------------
def set_memory(key, value):

    memory[key] = value
    save_memory(memory)


def get_memory(key):

    return memory.get(key)


# ----------------------------
# AUTO LEARN FROM TEXT
# ----------------------------
def auto_learn(text):

    text = text.lower()

    # NAME
    if "my name is" in text:
        value = text.replace("my name is", "").strip()
        set_memory("name", value)
        remember_fact("name", value, "personal")
        return f"I'll remember your name is {value}"

    # AGE
    if "my age is" in text:
        value = text.replace("my age is", "").strip()
        set_memory("age", value)
        remember_fact("age", value, "personal")
        return f"I'll remember your age is {value}"

    # PREFERENCES
    if "i like" in text:
        value = text.replace("i like", "").strip()
        remember_fact("preference", value, "preference")
        return f"Noted, you like {value}"

    return None


# ----------------------------
# SMART ANSWERING
# ----------------------------
def smart_recall(text):

    text = text.lower()

    if "what is my name" in text:
        return get_memory("name") or "I don't know your name yet"

    if "what is my age" in text:
        return get_memory("age") or "I don't know your age yet"

    if "what do i like" in text:
        facts = memory.get("facts", [])
        likes = [f["value"] for f in facts if f["category"] == "preference"]

        return ", ".join(likes) if likes else "I don't know your preferences yet"

    # generic search
    result = recall_fact(text)
    if result:
        return result

    return None