import subprocess
import sys
import os

def run(project):

    main = os.path.join(project, "main.py")

    subprocess.Popen(
        [sys.executable, main],
        cwd=project
    )