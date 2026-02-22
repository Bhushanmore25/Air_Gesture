import tkinter as tk
from tkinter import ttk
import subprocess
import os
import sys
import signal


class AirGestureGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Air Gesture OS")
        self.root.geometry("420x280")
        self.root.configure(bg="#0b1220")

        self.process = None
        self.build_ui()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="✋ Air Gesture OS",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg="#0b1220"
        )
        title.pack(pady=20)

        self.status = tk.Label(
            self.root,
            text="Status: 🔴 Stopped",
            font=("Segoe UI", 12),
            fg="#f87171",
            bg="#0b1220"
        )
        self.status.pack(pady=10)

        btn_frame = tk.Frame(self.root, bg="#0b1220")
        btn_frame.pack(pady=20)

        ttk.Button(btn_frame, text="▶ Start", command=self.start_engine).grid(row=0, column=0, padx=12)
        ttk.Button(btn_frame, text="⏹ Stop", command=self.stop_engine).grid(row=0, column=1, padx=12)

        footer = tk.Label(
            self.root,
            text="Gesture-based desktop & mouse control",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#0b1220"
        )
        footer.pack(side="bottom", pady=10)

    def start_engine(self):
        if self.process is not None:
            return

        self.status.config(text="Status: 🟢 Running", fg="#4ade80")

        project_root = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "..")
        )

        self.process = subprocess.Popen(
            [sys.executable, "src/main.py"],
            cwd=project_root,              # 🔥 THIS IS THE FIX
            env=os.environ
        )


    def stop_engine(self):
        if self.process:
            self.process.send_signal(signal.SIGTERM)
            self.process = None

        self.status.config(text="Status: 🔴 Stopped", fg="#f87171")


if __name__ == "__main__":
    root = tk.Tk()
    AirGestureGUI(root)
    root.mainloop()
