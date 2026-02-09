import subprocess
from config import IMAGES_FOLDER

def gemini_find_best_image():
    result = subprocess.check_output(
        f'gemini analyze "{IMAGES_FOLDER}"',
        shell=True
    ).decode()

    for line in result.splitlines():
        if "Recommended" in line:
            return line.split(":")[-1].strip()

    return None
