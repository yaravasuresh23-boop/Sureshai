from memory.personal_memory import (
    load_personal_memory,
    save_personal_memory
)


def process(task, parameters):

    memory = load_personal_memory()

    # -------------------------
    # Save Name
    # -------------------------
    if task == "update_user_name":

        memory["name"] = parameters["name"]
        save_personal_memory(memory)

        return f"I'll remember your name is {parameters['name']}."

    # -------------------------
    # Get Name
    # -------------------------
    elif task == "get_user_name":

        if "name" in memory:
            return f"Your name is {memory['name']}."
        else:
            return "I don't know your name yet."

    # -------------------------
    # Save Age
    # -------------------------
    elif task == "update_user_age":

        memory["age"] = parameters["age"]
        save_personal_memory(memory)

        return f"I'll remember you're {parameters['age']} years old."

    # -------------------------
    # Get Age
    # -------------------------
    elif task == "get_user_age":

        if "age" in memory:
            return f"You are {memory['age']} years old."
        else:
            return "I don't know your age yet."

    return None