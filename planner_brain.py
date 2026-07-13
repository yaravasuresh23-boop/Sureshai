from ai import ask_ai
import json


def create_plan(user_input):

    text = user_input.lower().strip()

    # =====================================================
    # USER PROFILE
    # =====================================================

    # Save Name
    if text.startswith("my name is"):

        name = user_input[10:].strip()

        return [
            {
                "agent": "user_profile_agent",
                "task": "update_user_name",
                "parameters": {
                    "name": name
                }
            }
        ]

    # Get Name
    if text in [
        "what is my name",
        "whats my name",
        "who am i"
    ]:

        return [
            {
                "agent": "user_profile_agent",
                "task": "get_user_name",
                "parameters": {}
            }
        ]

    # Save Age
    if text.startswith("i am ") and "years old" in text:

        age = text.replace("i am", "").replace("years old", "").strip()

        return [
            {
                "agent": "user_profile_agent",
                "task": "update_user_age",
                "parameters": {
                    "age": age
                }
            }
        ]

    if text.startswith("my age is"):

        age = text.replace("my age is", "").strip()

        return [
            {
                "agent": "user_profile_agent",
                "task": "update_user_age",
                "parameters": {
                    "age": age
                }
            }
        ]

    # Get Age
    if text in [
        "what is my age",
        "whats my age",
        "how old am i"
    ]:

        return [
            {
                "agent": "user_profile_agent",
                "task": "get_user_age",
                "parameters": {}
            }
        ]

    # =====================================================
    # APPS
    # =====================================================

    if text.startswith("open "):

        return [
            {
                "agent": "app_agent",
                "task": text,
                "parameters": {}
            }
        ]

    # =====================================================
    # BROWSER
    # =====================================================

    if text.startswith("search "):

        return [
            {
                "agent": "browser_agent",
                "task": text,
                "parameters": {}
            }
        ]

    # =====================================================
    # FILES
    # =====================================================

    if (
        "create file" in text
        or "make file" in text
        or "delete file" in text
        or "list files" in text
        or "current directory" in text
        or "create folder" in text
    ):

        return [
            {
                "agent": "file_agent",
                "task": text,
                "parameters": {}
            }
        ]

    # =====================================================
    # AI PLANNER
    # =====================================================

    prompt = f"""
You are an AI planner.

Return ONLY valid JSON.

Allowed agents:

- user_profile_agent
- app_agent
- browser_agent
- file_agent
- coding_agent

Never create agents like:

- inquiry_agent
- identification_agent
- memory_agent

Example:

[
    {{
        "agent":"coding_agent",
        "task":"write python calculator",
        "parameters": {{}}
    }}
]

User:
{user_input}
"""

    response = ask_ai(prompt)

    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    print("Planner Response:")
    print(response)

    try:
        return json.loads(response)

    except Exception as e:
        print("Planner Error:", e)
        return []