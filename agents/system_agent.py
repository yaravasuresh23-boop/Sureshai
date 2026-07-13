import os
import platform
import subprocess
import pyautogui
from datetime import datetime


class SystemAgent:

    def can_handle(self, text):
        text = text.lower()

        commands = [
            "shutdown",
            "restart",
            "lock",
            "sleep",
            "system info",
            "screenshot",
            "take screenshot",
            "capture screen"
        ]

        return any(cmd in text for cmd in commands)

    def handle(self, text):
        text = text.lower()

        # Shutdown
        if "shutdown" in text:
            os.system("shutdown /s /t 0")
            return "Shutting down system."

        # Restart
        if "restart" in text:
            os.system("shutdown /r /t 0")
            return "Restarting system."

        # Lock
        if "lock" in text:
            os.system("rundll32.exe user32.dll,LockWorkStation")
            return "Locking system."

        # Sleep
        if "sleep" in text:
            try:
                subprocess.run(
                    ["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"],
                    check=True
                )
                return "Putting system to sleep."
            except Exception as e:
                return f"Sleep failed: {e}"

        # System Info
        if "system info" in text:
            return (
                f"OS: {platform.system()}\n"
                f"Release: {platform.release()}\n"
                f"Version: {platform.version()}"
            )

        # Screenshot
        if (
            "screenshot" in text
            or "take screenshot" in text
            or "capture screen" in text
        ):
            folder = "screenshots"
            os.makedirs(folder, exist_ok=True)

            filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
            path = os.path.join(folder, filename)

            try:
                pyautogui.screenshot(path)
                return f"Screenshot saved to:\n{path}"
            except Exception as e:
                return f"Screenshot failed: {e}"

        return "SystemAgent could not handle the request."