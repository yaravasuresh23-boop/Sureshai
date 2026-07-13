from commands.search import search_web


class BrowserAgent:

    def can_handle(self, text):
        text = text.lower()

        keywords = [
            "search",
            "google",
            "browser",
            "look up",
            "find on web",
            "internet"
        ]

        return any(k in text for k in keywords)


    def execute(self, text):

        try:
            result = search_web(text)
            if result:
                return result

            return "No results found."

        except Exception as e:
            return f"Browser error: {str(e)}"