from ai import ask_ai
import json

def plan_task(user_input):

    prompt = f"""
Convert this request into JSON.

Request:
{user_input}

Format:

[
  {{
    "agent": "",
    "task": ""
  }}
]
"""

    response = ask_ai(prompt)

    try:
        return json.loads(response)

    except Exception:
        return []