import os
import subprocess
import threading
import time
import webbrowser


class ProjectLauncher:

    def launch(self, project_path, run_command, open_url=None):
        """
        Launch any project using the AI-generated command.
        """

        print(f"🚀 Launching: {project_path}")

        process = subprocess.Popen(
            run_command,
            cwd=project_path,
            shell=True
        )

        if open_url:
            threading.Thread(
                target=self._open_browser,
                args=(open_url,),
                daemon=True
            ).start()

        return process

    def _open_browser(self, url):
        time.sleep(3)
        webbrowser.open(url)