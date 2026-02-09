def route(cmd):
    if "revert start" in cmd:
        return "START"

    if "start the air touch" in cmd:
        return "GESTURE_ON"

    if "run my website" in cmd:
        return "RUN_SITE"

    if "open my images folder" in cmd:
        return "OPEN_IMAGES"

    if "search for a good pic" in cmd:
        return "GEMINI_SEARCH"

    if "change background pic" in cmd:
        return "CHANGE_BG"

    if "revert open the website" in cmd:
        return "OPEN_SITE"

    return "UNKNOWN"
