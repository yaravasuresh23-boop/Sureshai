from agents.system_agent import SystemAgent
from agents.file_agent import FileAgent
from agents.app_agent import AppAgent
from agents.browser_agent import BrowserAgent
from agents.coding_agent import CodingAgent
from agents.memory_agent import MemoryAgent
from agents.greeting_agent import GreetingAgent


class AgentManager:

    def __init__(self):
        self.agents = [
            GreetingAgent(),
            SystemAgent(),
            FileAgent(),
            AppAgent(),
            BrowserAgent(),
            CodingAgent(),
            MemoryAgent()
        ]


    def execute(self, text):

        text = text.strip().lower()

        best_result = None
        best_priority = -1

        for agent in self.agents:

            try:
                if agent.can_handle(text):

                    print(f"[Agent Matched]: {agent.__class__.__name__}")

                    result = agent.execute(text)

                    if result:

                        priority = getattr(agent, "priority", 1)

                        # keep highest priority result
                        if priority > best_priority:
                            best_priority = priority
                            best_result = result

            except Exception as e:
                print(f"[Agent Error] {agent.__class__.__name__}: {e}")

        if best_result:
            return best_result

        return self.fallback(text)