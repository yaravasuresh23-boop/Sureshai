class BaseAgent:

    def can_handle(self, text):
        return False

    def execute(self, text):
        return None