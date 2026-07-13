from PIL import ImageGrab
from datetime import datetime
import os

def take_screenshot():
    os.makedirs("screenshots", exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
    path = os.path.join("screenshots", filename)

    img = ImageGrab.grab()
    img.save(path)

    return f"Screenshot saved:\n{path}"