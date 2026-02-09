import os
import subprocess
from config import IMAGES_FOLDER

def open_images_folder():
    subprocess.Popen(f'explorer "{IMAGES_FOLDER}"')
