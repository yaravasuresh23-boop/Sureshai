from memory.memory_store import load_memory, save_memory


memory = load_memory()


def remember(key, value):

    memory[key] = value
    save_memory(memory)


def recall(key):

    return memory.get(key, None)


def memory_summary():

    return memory