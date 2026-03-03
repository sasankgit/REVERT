import os
import threading
import subprocess
import customtkinter as ctk
from tkinter import filedialog
from tkinter import messagebox
from voice import listen, speak
from router import route
from gestures import start_gesture_control
from website import run_website, open_site
from filesystem import open_images_folder
from gemini_bridge import gemini_find_best_image
from code_editor import change_background

# Configure CustomTkinter
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class RevertApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Revert AI Dashboard")
        self.geometry("900x600")
        
        self.is_listening = False
        
        # Grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(8, weight=1)
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Revert Bot", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.voice_btn = ctk.CTkButton(self.sidebar_frame, text="Start Voice Assistant", command=self.toggle_voice)
        self.voice_btn.grid(row=1, column=0, padx=20, pady=10)
        
        self.gesture_btn = ctk.CTkButton(self.sidebar_frame, text="Start Air Gestures", command=self.run_gestures)
        self.gesture_btn.grid(row=2, column=0, padx=20, pady=10)
        
        self.run_site_btn = ctk.CTkButton(self.sidebar_frame, text="Run Website", command=lambda: self.execute_action("RUN_SITE", None))
        self.run_site_btn.grid(row=3, column=0, padx=20, pady=10)
        
        self.open_img_btn = ctk.CTkButton(self.sidebar_frame, text="Open Images", command=lambda: self.execute_action("OPEN_IMAGES", None))
        self.open_img_btn.grid(row=4, column=0, padx=20, pady=10)
        
        self.gemini_search_btn = ctk.CTkButton(self.sidebar_frame, text="Gemini Search", command=lambda: self.execute_action("GEMINI_SEARCH", None))
        self.gemini_search_btn.grid(row=5, column=0, padx=20, pady=10)
        
        self.change_bg_btn = ctk.CTkButton(self.sidebar_frame, text="Change Background", command=lambda: self.execute_action("CHANGE_BG", None))
        self.change_bg_btn.grid(row=6, column=0, padx=20, pady=10)
        
        # Main area
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)
        
        # Text Log
        self.log_textbox = ctk.CTkTextbox(self.main_frame, font=ctk.CTkFont(size=14))
        self.log_textbox.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.log_textbox.insert("0.0", "Welcome to Revert Autonomous Assistant!\n")
        self.log_textbox.configure(state="disabled")
        
        # CMD / Gemini Section
        self.cmd_frame = ctk.CTkFrame(self.main_frame)
        self.cmd_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")
        self.cmd_frame.grid_columnconfigure(1, weight=1)
        
        self.cmd_label = ctk.CTkLabel(self.cmd_frame, text="Call Gemini in CMD:")
        self.cmd_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        self.folder_var = ctk.StringVar()
        self.folder_entry = ctk.CTkEntry(self.cmd_frame, textvariable=self.folder_var, placeholder_text="Select target folder...")
        self.folder_entry.grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
        
        self.browse_btn = ctk.CTkButton(self.cmd_frame, text="Browse", width=80, command=self.browse_folder)
        self.browse_btn.grid(row=1, column=2, padx=10, pady=5)
        
        self.task_var = ctk.StringVar()
        self.task_entry = ctk.CTkEntry(self.cmd_frame, textvariable=self.task_var, placeholder_text="Enter custom task for Gemini...")
        self.task_entry.grid(row=2, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
        self.task_entry.bind("<Return>", lambda e: self.run_custom_task())
        
        self.run_cmd_btn = ctk.CTkButton(self.cmd_frame, text="Execute Task", width=80, command=self.run_custom_task)
        self.run_cmd_btn.grid(row=2, column=2, padx=10, pady=5)
        
    def log(self, text, is_user=False, is_status=False):
        self.log_textbox.configure(state="normal")
        if is_status:
            msg = f"[System] {text}\n"
        else:
            prefix = "User: " if is_user else "Revert: "
            msg = f"{prefix}{text}\n"
        self.log_textbox.insert("end", msg)
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def toggle_voice(self):
        if not self.is_listening:
            self.is_listening = True
            self.voice_btn.configure(text="Stop Voice Assistant", fg_color="red")
            self.log("Starting voice assistant...", is_status=True)
            threading.Thread(target=self.voice_loop, daemon=True).start()
        else:
            self.is_listening = False
            self.voice_btn.configure(text="Start Voice Assistant", fg_color=["#3a7ebf", "#1f538d"])
            self.log("Stopping voice assistant...", is_status=True)

    def voice_loop(self):
        while self.is_listening:
            cmd_text = listen(update_ui_cb=self.log)
            if not self.is_listening:
                break
            if cmd_text:
                self.log(f"Routing command...", is_status=True)
                folder = self.folder_var.get()
                action, task_desc = route(cmd_text, folder_path=folder if folder else None)
                self.execute_action(action, task_desc)

    def execute_action(self, action, task_desc):
        if action == "START":
            speak("Start command confirmed.", update_ui_cb=self.log)

        elif action == "GESTURE_ON":
            speak("Air touch activated.", update_ui_cb=self.log)
            self.run_gestures()

        elif action == "RUN_SITE":
            speak("Running your website.", update_ui_cb=self.log)
            threading.Thread(target=run_website, daemon=True).start()

        elif action == "OPEN_IMAGES":
            speak("Opening images folder.", update_ui_cb=self.log)
            threading.Thread(target=open_images_folder, daemon=True).start()

        elif action == "GEMINI_SEARCH":
            speak("Searching best image.", update_ui_cb=self.log)
            def search_task():
                img = gemini_find_best_image()
                if img:
                    speak(f"Best image found: {img}", update_ui_cb=self.log)
                else:
                    speak("No suitable image found.", update_ui_cb=self.log)
            threading.Thread(target=search_task, daemon=True).start()

        elif action == "CHANGE_BG":
            speak("Changing background image.", update_ui_cb=self.log)
            # Hardcoded as in original script
            def bg_task():
                change_background("src/App.css", "wave.svg")
                speak("Background updated.", update_ui_cb=self.log)
            threading.Thread(target=bg_task, daemon=True).start()

        elif action == "OPEN_SITE":
            speak("Opening the website.", update_ui_cb=self.log)
            threading.Thread(target=open_site, daemon=True).start()
            
        elif action == "PC_TASK":
            if task_desc:
                self.run_cmd_gemini(task_desc)
            else:
                speak("I didn't understand the task.", update_ui_cb=self.log)

    def run_gestures(self):
        threading.Thread(target=start_gesture_control, daemon=True).start()
        self.log("Air gestures started. Press ESC in the camera window to stop.", is_status=True)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)

    def run_custom_task(self):
        task = self.task_var.get()
        if task:
            self.run_cmd_gemini(task)
            self.task_var.set("")

    def run_cmd_gemini(self, task_desc):
        folder = self.folder_var.get()
        if not folder:
            folder = os.getcwd()
            self.log(f"No folder selected. Using current directory: {folder}", is_status=True)
            
        speak(f"Executing task with Gemini: {task_desc}", update_ui_cb=self.log)
        
        # Open a new CMD window and run the gemini CLI command
        # Windows specific: start cmd /k "command"
        try:
            cmd = f'start cmd /k "gemini \"{task_desc}\""'
            subprocess.Popen(cmd, cwd=folder, shell=True)
            self.log(f"Opened CMD for Gemini task in {folder}", is_status=True)
        except Exception as e:
            self.log(f"Failed to start Gemini task: {e}", is_status=True)


if __name__ == "__main__":
    app = RevertApp()
    app.mainloop()
