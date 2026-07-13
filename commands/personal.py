from personal_memory import load_personal_memory, save_personal_memory

def personal_command(text):

    text = text.lower()
    memory = load_personal_memory()

    # Save name
    if text.startswith("my name is "):
        name = text.replace("my name is ", "").strip()
        memory["name"] = name
        save_personal_memory(memory)
        return f"I'll remember your name is {name.title()}."

    # Recall name
    if "what is my name" in text:
        if "name" in memory:
            return f"Your name is {memory['name'].title()}."
        else:
            return "I don't know your name yet."

    return None