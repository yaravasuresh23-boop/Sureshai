import os
import webbrowser


def file_manager(text):
    text = text.lower().strip()

    # ==========================
    # Create File
    # ==========================
    if text.startswith("create file "):
        filename = text.replace("create file ", "").strip()

        try:
            with open(filename, "w") as f:
                pass
            return f"File '{filename}' created."
        except Exception as e:
            return f"Error: {e}"

    # ==========================
    # Read File
    # ==========================
    elif text.startswith("read file "):
        filename = text.replace("read file ", "").strip()

        if os.path.exists(filename):
            with open(filename, "r") as f:
                return f.read()

        return "File not found."

    # ==========================
    # Delete File
    # ==========================
    elif text.startswith("delete file "):
        filename = text.replace("delete file ", "").strip()

        if os.path.exists(filename):
            os.remove(filename)
            return f"File '{filename}' deleted."

        return "File not found."

    # ==========================
    # List Files
    # ==========================
    elif text == "list files" or text == "show files":
        files = os.listdir()

        if not files:
            return "No files found."

        return "\n".join(files)

    # ==========================
    # Create Folder
    # ==========================
    elif text.startswith("create folder"):
        name = (
            text.replace("create a folder called", "")
                .replace("create folder called", "")
                .replace("create folder", "")
                .strip()
        )

        if not name:
            return "Folder name missing."

        os.makedirs(name, exist_ok=True)
        return f"Folder '{name}' created."

    # ==========================
    # Current Directory
    # ==========================
    elif text == "current directory" or text == "where am i":
        return os.getcwd()

    # ==========================
    # Change Directory
    # ==========================
    elif text.startswith("change directory to"):
        path = text.replace("change directory to", "").strip()

        try:
            os.chdir(path)
            return f"Current directory:\n{os.getcwd()}"
        except Exception as e:
            return f"Error: {e}"

    # ==========================
    # Google Search
    # ==========================
    elif text.startswith("search "):
        query = text.replace("search ", "").strip()

        webbrowser.open(f"https://www.google.com/search?q={query}")

        return f"Searching Google for '{query}'."

    # ==========================
    # Create Python Project
    # ==========================
    elif text == "create python project":

        project = "PythonProject"

        os.makedirs(project, exist_ok=True)
        os.makedirs(os.path.join(project, "src"), exist_ok=True)
        os.makedirs(os.path.join(project, "tests"), exist_ok=True)

        with open(os.path.join(project, "README.md"), "w") as f:
            f.write("# Python Project\n")

        with open(os.path.join(project, "requirements.txt"), "w") as f:
            pass

        with open(os.path.join(project, "src", "main.py"), "w") as f:
            f.write('print("Hello World")\n')

        return "Python project created successfully."

    # IMPORTANT: Return None if no command matches
    return None