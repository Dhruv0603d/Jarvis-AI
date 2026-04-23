import pyautogui

def handle_media(query):

    if "pause" in query:
        pyautogui.press("k")
        return True

    if "next video" in query:
        pyautogui.hotkey("shift", "n")
        return True

    if "previous video" in query:
        pyautogui.hotkey("shift", "p")
        return True

    return False