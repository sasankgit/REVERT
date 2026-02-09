import subprocess
import webbrowser
from config import WEBSITE_PATH, WEBSITE_PORT

def run_website():
    subprocess.Popen("npm run dev", cwd=WEBSITE_PATH, shell=True)

def open_site():
    webbrowser.open(f"http://localhost:{WEBSITE_PORT}")
