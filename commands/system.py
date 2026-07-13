import psutil
import os


def system_command(text):

    text = text.lower()

    # Battery
    if "battery" in text:
        battery = psutil.sensors_battery()

        if battery:
            return f"Battery is {battery.percent}%"
        else:
            return "Battery information unavailable."

    # RAM
    elif "ram usage" in text:
        ram = psutil.virtual_memory()
        return f"RAM usage is {ram.percent}%"

    # CPU
    elif "cpu usage" in text:
        cpu = psutil.cpu_percent(interval=1)
        return f"CPU usage is {cpu}%"

    # Shutdown
    elif "shutdown pc" in text:
        os.system("shutdown /s /t 5")
        return "Shutting down in 5 seconds."

    # Restart
    elif "restart pc" in text:
        os.system("shutdown /r /t 5")
        return "Restarting in 5 seconds."

    return None