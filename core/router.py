def route_intent(text):

    text = text.lower()

    if any(x in text for x in ["open", "launch", "start"]):
        return "app"

    if any(x in text for x in ["create file", "delete file", "folder"]):
        return "file"

    if any(x in text for x in ["search", "google", "browser"]):
        return "browser"

    if any(x in text for x in ["write code", "create project", "python"]):
        return "coding"

    if any(x in text for x in ["remember", "my name", "my age"]):
        return "memory"

    return "ai"