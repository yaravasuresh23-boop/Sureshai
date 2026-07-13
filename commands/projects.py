import os

def project_command(text):

    text = text.lower()

    if text.startswith("create python project called "):

        project_name = text.replace(
            "create python project called ",
            ""
        )

        os.makedirs(project_name, exist_ok=True)

        with open(f"{project_name}/main.py", "w") as f:
            f.write('print("Hello World")')

        with open(f"{project_name}/requirements.txt", "w") as f:
            f.write("")

        return f"Python project '{project_name}' created."

    return None