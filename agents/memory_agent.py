from memory.smart_memory import auto_learn, smart_recall


class MemoryAgent:

    def can_handle(self, text):
        text = text.lower()

        keywords = [
            "my name is",
            "my age is",
            "what is my name",
            "what is my age",
            "i like",
            "what do i like"
        ]

        return any(k in text for k in keywords)

    def execute(self, text):
        # try learning first
        learn_result = auto_learn(text)

        # try recalling memory
        recall_result = smart_recall(text)

        if learn_result and recall_result:
            return f"{learn_result} | {recall_result}"

        if learn_result:
            return learn_result

        if recall_result:
            return recall_result

        return "No memory action triggered"