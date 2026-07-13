class SureshAI:

    def __init__(self):
        self.agents = []

    def register(self, agent):
        self.agents.append(agent)

    def process(self, text):

        for agent in self.agents:

            response = agent(text)

            if response:
                return response

        return None