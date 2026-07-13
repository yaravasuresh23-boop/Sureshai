from agents.memory_agent import MemoryAgent
from agents.app_agent import AppAgent
from agents.file_agent import FileAgent
from agents.coding_agent import CodingAgent
from ai import ask_ai


class Brain:

    def __init__(self):
        self.agents = [
            MemoryAgent(),
            AppAgent(),
            FileAgent(),
            CodingAgent(),
        ]

    def process(self, text):
        text = text.strip()

        for agent in self.agents:
            try:
                if agent.can_handle(text):
                    return agent.execute(text)

            except Exception as e:
                return f"Error: {e}"

        # No agent handled it → Ask AI
        return ask_ai(text)