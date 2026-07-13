from agents.registry import register


def music_agent(task):

    if "play music" in task.lower():
        return "Playing music..."

    return None


register(music_agent)