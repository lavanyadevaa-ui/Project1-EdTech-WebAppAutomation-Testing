import os
from datetime import datetime


def capture_screenshot(driver, name):

    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    file_name = datetime.now().strftime("%Y%m%d_%H%M%S")

    path = f"screenshots/{name}_{file_name}.png"

    driver.save_screenshot(path)

    return path