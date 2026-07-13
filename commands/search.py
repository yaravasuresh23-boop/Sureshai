import webbrowser

def search_web(text):

    if text.startswith("search "):
        query = text.replace("search ", "")

        webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )

        return f"Searching for {query}"

    return None