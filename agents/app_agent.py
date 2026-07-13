import os
import urllib.parse
import webbrowser


class AppAgent:

    def can_handle(self, text):
        text = text.lower()
        keywords = ["open", "run", "start", "launch", "search"]
        return any(word in text for word in keywords)

    def execute(self, text):
        text = text.lower().strip()

        results = []

        parts = self.split_commands(text)

        for part in parts:
            part = part.strip()

            # -------------------
            # CHROME
            # -------------------
            if "chrome" in part:
                os.system("start chrome")
                results.append("Chrome opened")

            # -------------------
            # CALCULATOR
            # -------------------
            elif "calculator" in part:
                os.system("calc")
                results.append("Calculator opened")

            # -------------------
            # NOTEPAD
            # -------------------
            elif "notepad" in part:
                os.system("notepad")
                results.append("Notepad opened")

            # -------------------
            # WEB SEARCH
            # -------------------
            if "search" in part:
                query = part.split("search", 1)[1].strip()

                if not query:
                    query = part.replace("search", "").strip()

                if query:
                    url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
                    webbrowser.open(url)
                    results.append(f"Searched: {query}")

        if results:
            return "[AppAgent] " + " | ".join(results)

        return None

    def split_commands(self, text):
        separators = [" and ", " then ", " & ", ","]
        for sep in separators:
            text = text.replace(sep, "|")
        return text.split("|")