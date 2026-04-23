import webbrowser
import pyautogui
import os
import datetime
import wikipedia
import pywhatkit
import time
from speech import speak

def handle_command(query):

    print("COMMAND:", query)

    # 🌐 SEARCH
    if "search" in query:
        term = query.replace("search", "")
        webbrowser.open(f"https://www.google.com/search?q={term}")
        speak(f"Searching {term}")

    elif "open" in query:
        site = query.replace("open", "").strip()
        webbrowser.open(f"https://{site}.com")
        speak(f"Opening {site}")

    # 🎬 PLAY YOUTUBE
    elif "play" in query:
        song = query.replace("play", "")
        pywhatkit.playonyt(song)
        speak(f"Playing {song}")

    # 🧠 KNOWLEDGE
    elif "who is" in query or "what is" in query:
        try:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        except:
            speak("No info found")

    # ⏰ TIME
    elif "time" in query:
        speak(datetime.datetime.now().strftime("%H:%M"))

    # 💻 APPS
    elif "notepad" in query:
        os.system("notepad")

    elif "calculator" in query:
        os.system("calc")

    elif "chrome" in query:
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    # 📂 FILES
    elif "downloads" in query:
        os.startfile("C:\\Users\\Dave\\Downloads")

    elif "documents" in query:
        os.startfile("C:\\Users\\Dave\\Documents")

    # ⚙️ SYSTEM
    elif "shutdown" in query:
        os.system("shutdown /s /t 5")

    elif "restart" in query:
        os.system("shutdown /r /t 5")

    # 🔊 VOLUME
    elif "volume up" in query:
        pyautogui.press("volumeup")

    elif "volume down" in query:
        pyautogui.press("volumedown")

    elif "mute" in query:
        pyautogui.press("volumemute")

    # 🎬 YOUTUBE CONTROL
    elif "pause" in query or "resume" in query:
        pyautogui.press("k")

    elif "next video" in query or "next" in query:
        pyautogui.hotkey("shift", "n")

    elif "previous video" in query:
        pyautogui.hotkey("shift", "p")

    elif "fullscreen" in query:
        pyautogui.press("f")

    elif "back" in query:
        pyautogui.hotkey("alt", "left")

    # 🖥️ TAB CONTROL
    elif "new tab" in query:
        pyautogui.hotkey("ctrl", "t")

    elif "close tab" in query:
        pyautogui.hotkey("ctrl", "w")

    elif "switch tab" in query:
        pyautogui.hotkey("ctrl", "tab")

    # ⌨️ TYPE
    elif "type" in query:
        text = query.replace("type", "")
        pyautogui.write(text)

    # 📸 SCREENSHOT
    elif "screenshot" in query:
        img = pyautogui.screenshot()
        img.save("screenshot.png")
        speak("Screenshot taken")

    # 🧠 MEMORY
    elif "remember" in query:
        note = query.replace("remember", "")
        with open("memory.txt", "a") as f:
            f.write(note + "\n")
        speak("Saved")

    elif "what do you remember" in query:
        try:
            with open("memory.txt") as f:
                speak(f.read())
        except:
            speak("Nothing saved")

    # ➗ CALCULATE
    elif "calculate" in query:
        try:
            result = eval(query.replace("calculate", ""))
            speak(result)
        except:
            speak("Error in calculation")


    elif "Jarvis Crake a joke for me " in query:
        speak("Why do programmers hate bugs? Because they can't debug life")

    elif "your name" in query:
        speak("I am Jarvis")

    # ❌ EXIT
    elif "Goodbye Jarvis" in query:
        speak("Goodbye Dhruv")
        exit()

    else:
        speak("Command not recognized")