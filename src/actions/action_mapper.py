# src/actions/action_mapper.py
from actions.os_actions import (
    next_desktop, 
    previous_desktop,
    mouse_move,
    mouse_click,
    minimize_apps,
    maximize_apps,
    open_keyboard,
    close_keyboard
)

def handle_action(gesture_name: str):
    if gesture_name == "SWIPE_RIGHT":
        next_desktop()
    elif gesture_name == "SWIPE_LEFT":
        previous_desktop()
    elif gesture_name == "SWIPE_UP":
        maximize_apps()
    elif gesture_name == "SWIPE_DOWN":
        minimize_apps()
    elif gesture_name == "OPEN_PALM":
        open_keyboard()
    elif gesture_name == "CLOSE_PALM":
        close_keyboard()

def handle_mouse_move(x, y):
    """Handle mouse movement for gesture control"""
    mouse_move(x, y)

def handle_mouse_click(click_type='left'):
    """
    Handle mouse click based on finger gesture.
    click_type can be 'left' or 'right'
    """
    mouse_click(button=click_type)
