import os
import re
import subprocess
import threading
import time
import webbrowser


def create_project(project_name, ai_response):

    project_path = os.path.join("Projects", project_name)
    os.makedirs(project_path, exist_ok=True)

    pattern = r"###\s+(.+?)\n(.*?)(?=\n###\s+|\Z)"

    run_command = None
    open_url = None

    for filename, content in re.findall(pattern, ai_response, re.DOTALL):

        filename = filename.strip()

        if filename.upper() == "RUN":
            run_command = content.strip()
            continue

        if filename.upper() == "URL":
            open_url = content.strip()
            continue

        filepath = os.path.join(project_path, filename)

        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content.rstrip())

        print("Saved:", filename)

    print("Project created:", project_path)

    if run_command:

        subprocess.Popen(
            run_command,
            cwd=project_path,
            shell=True
        )

        if open_url and open_url.upper() != "NONE":

            def open_browser():
                time.sleep(3)
                webbrowser.open(open_url)

            threading.Thread(
                target=open_browser,
                daemon=True
            ).start()

    return project_path