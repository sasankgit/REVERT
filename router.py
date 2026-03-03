import json
import re

def parse_command_llm(cmd_text, target_folder=""):
    cmd = cmd_text.lower()
    
    try:
        import ollama
        prompt = f"""
You are the brain of Revert, an autonomous voice assistant.
Map the user command to one of these actions:
1. START: start the assistant normally
2. GESTURE_ON: start air touch / gestures
3. RUN_SITE: run my website
4. OPEN_IMAGES: open images folder
5. GEMINI_SEARCH: search for a good pic
6. CHANGE_BG: change background pic
7. OPEN_SITE: open the website in browser
8. PC_TASK: Any other custom task the user wants to do on their PC (e.g., refactoring, writing a script, asking a general question). If this, extract the specific task instruction.

Respond strictly in JSON format like: {{"action": "ACTION_NAME", "task": "task description if PC_TASK else null"}}

User command: "{cmd_text}"
"""
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
        content = response['message']['content']
        match = re.search(r'\{.*\}', content, re.DOTALL)
        if match:
            data = json.loads(match.group(0))
            return data.get("action", "UNKNOWN"), data.get("task", None)
    except Exception as e:
        print("Ollama failed or not available, using fallback:", e)

    # Fallback mappings
    if "revert start" in cmd:
        return "START", None
    if "start the air touch" in cmd or "gesture" in cmd or "air touch" in cmd:
        return "GESTURE_ON", None
    if "run my website" in cmd:
        return "RUN_SITE", None
    if "open my images" in cmd or "open image folder" in cmd:
        return "OPEN_IMAGES", None
    if "search for a good pic" in cmd or "find best image" in cmd:
        return "GEMINI_SEARCH", None
    if "change background pic" in cmd or "change background" in cmd:
        return "CHANGE_BG", None
    if "open the website" in cmd or "open site" in cmd:
        return "OPEN_SITE", None
    
    # If not a recognized internal command, treat it as a PC task
    return "PC_TASK", cmd_text

def route(cmd, folder_path=None):
    if not cmd.strip():
        return "UNKNOWN", None
    
    action, task_desc = parse_command_llm(cmd, folder_path)
    return action, task_desc
