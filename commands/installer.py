import subprocess
import sys
import os

def install(project):

    req = os.path.join(project, "requirements.txt")

    if os.path.exists(req):

        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", req],
            cwd=project
        )