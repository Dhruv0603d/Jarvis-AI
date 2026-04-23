import webbrowser
from speech import speak
import pywhatkit

def handle_web(query):

    if "search" in query:
        term = query.replace("search", "")
        webbrowser.open(f"https://google.com/search?q={term}")
        speak(f"Searching {term}")
        return True

    if "open" in query:
        site = query.replace("open", "").strip()
        webbrowser.open(f"https://{site}.com")
        speak(f"Opening {site}")
        return True

    if "play" in query:
        song = query.replace("play", "")
        pywhatkit.playonyt(song)
        speak(f"Playing {song}")
        return True

    return False