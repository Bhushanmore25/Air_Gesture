# src/actions/os_actions.py
import subprocess
import pyautogui
import platform
import autopy
def next_desktop():
    if(platform.system()=="Windows"):
        pyautogui.hotkey('ctrl', 'win', 'right')
    else:
        subprocess.run(["xdotool", "key", "Ctrl+Alt+Right"])

def previous_desktop():
    if(platform.system()=="Windows"):
        pyautogui.hotkey('ctrl', 'win', 'left')
    else:
        subprocess.run(["xdotool", "key", "Ctrl+Alt+Left"])

def mouse_move(x, y):
    """Move mouse to absolute screen position"""
    autopy.mouse.move(x, y)

def mouse_click(button='left'):
    """Perform mouse click. Button can be 'left', 'right', or 'middle'"""
    if button=='left':
        autopy.mouse.click()
    else:
        autopy.mouse.click(autopy.mouse.Button.RIGHT)

def get_screen_size():
    """Get screen resolution in pixels"""
    return pyautogui.size()

def minimize_apps():
    """Minimize all apps"""
    return pyautogui.hotkey('win', 'm')

def maximize_apps():
    """Maximize all apps"""
    return pyautogui.hotkey('win', 'shift','m')

def open_keyboard():
    """Open Keyboard"""
    # print("Open Keyboard")
    pass
    
def close_keyboard():
    """Close Keyboard"""
    # print("close Keyboard")
    pass
