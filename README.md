✋ Air Gesture OS

Air Gesture OS is a computer vision–based system that allows users to control desktop workspaces and mouse actions using hand gestures, without touching the keyboard or mouse.

It uses a webcam, MediaPipe hand tracking, and OS-level automation to provide a touchless human–computer interaction (HCI) experience.

🚀 Features (Implemented)
🖥️ Desktop Control

Swipe left → right → switch to next desktop

Swipe right → left → switch to previous desktop

Works with Ubuntu (GNOME, Xorg)

🖱️ Air Mouse

Move the mouse pointer using index finger

Smooth cursor movement with jitter reduction

Active gesture region for safe control

🖱️ Mouse Click Gestures

Left click → Index + Middle finger up

Right click → Index + Pinky finger up

Click cooldown to avoid accidental clicks

🎥 Camera Preview

Floating OpenCV camera window

FPS counter

Gesture control region overlay

Always-on-top window for demos & recording

🧠 Gesture Engine

Modular gesture detection system

Easy to add new gestures

Clean separation between detection and OS actions

🪟 GUI Launcher

Simple GUI to start/stop gesture control

No need to run the engine manually from terminal

Engine runs as a separate process for stability

🧱 Project Architecture
air-gesture-os/
├── src/
│   ├── main.py                # Core engine entry point
│   ├── core/                  # Camera, tracking & pipeline
│   │   ├── camera.py
│   │   ├── hand_tracker.py
│   │   └── pipeline.py
│   ├── engine/                # Gesture processing logic
│   │   ├── gesture_engine.py
│   │   └── state_machine.py
│   ├── gestures/              # Individual gesture definitions
│   │   ├── swipe.py
│   │   ├── fist.py
│   │   ├── open_palm.py
│   │   └── ...
│   ├── actions/               # OS-level actions
│   │   ├── os_actions.py
│   │   └── action_mapper.py
│   ├── gui/                   # GUI launcher
│   │   └── app.py
│   └── utils/
├── requirements.txt
└── README.md

🛠️ Tech Stack

Python 3.10

OpenCV

MediaPipe

PyAutoGUI

Tkinter (GUI)

xdotool (Linux desktop control)

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone <your-repo-url>
cd air-gesture-os

2️⃣ Create virtual environment
python3 -m venv venv
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Install system dependency (Ubuntu)
sudo apt install xdotool

▶️ How to Run
Option 1: Run Engine Directly (Development)
export PYTHONPATH=src
python src/main.py

Option 2: Run with GUI (Recommended)
export PYTHONPATH=src
python src/gui/app.py


⚠️ Always run from the project root, not from src/gui.

🖥️ OS Requirements

Ubuntu (GNOME)

Xorg session required
(Wayland does not fully support OpenCV window control)

Check session type:

echo $XDG_SESSION_TYPE


If it says wayland, log out and select Ubuntu on Xorg.

🧠 How It Works (High Level)

Camera captures frames

MediaPipe detects hand landmarks

Gesture engine classifies gestures

Action mapper triggers OS actions

Mouse & desktop control run in parallel

GUI manages engine lifecycle

📌 Current Limitations

Designed for Ubuntu (Linux) only

Requires Xorg (not Wayland)

Gesture sensitivity not yet configurable via UI

🔮 Planned Features

Gesture sensitivity settings

Mode switching (Desktop / Mouse only)

System tray integration

Auto-start on boot

Gesture help & tutorial screen

Additional gestures (volume, zoom, scroll)
