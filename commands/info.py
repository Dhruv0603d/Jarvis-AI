import wikipedia
import datetime
from speech import speak

def handle_info(query):

    if "who is" in query or "what is" in query:
        try:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        except:
            speak("No information found")
        return True

    if "time" in query:
        speak(datetime.datetime.now().strftime("%H:%M"))
        return True

    if "date" in query:
        speak(datetime.datetime.now().strftime("%d %B %Y"))
        return True

    if "joke" in query:
        speak("Why do programmers prefer dark mode? Because light attracts bugs.")
        return True

    return False