import os
import pyautogui
from speech import speak

def handle_system(query):

    if "shutdown" in query:
        speak("Shutting down")
        os.system("shutdown /s /t 5")
        return True

    if "restart" in query:
        speak("Restarting")
        os.system("shutdown /r /t 5")
        return True

    if "volume up" in query:
        pyautogui.press("volumeup")
        return True

    if "volume down" in query:
        pyautogui.press("volumedown")
        return True

    return False