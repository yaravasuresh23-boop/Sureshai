class GreetingAgent:

    def can_handle(self, text):
        text = text.lower().strip()
        return text in ["hello", "hi", "hey"]

    def execute(self, text):
        return "Hello! How can I help you today?"