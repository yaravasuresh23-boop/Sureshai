from commands.screenshot import take_screenshot
from agents.registry import register_agent


@register_agent
def screenshot_agent(task):
    task = task.lower()

    keywords = [
        "screenshot",
        "take screenshot",
        "capture screen",
        "screen capture"
    ]

    for keyword in keywords:
        if keyword in task:
            return take_screenshot()

    return None