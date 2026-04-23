from speech import speak

def handle_memory(query):

    if "remember" in query:
        note = query.replace("remember", "")
        with open("memory.txt", "a") as f:
            f.write(note + "\n")
        speak("Saved")
        return True

    if "what do you remember" in query:
        try:
            with open("memory.txt") as f:
                speak(f.read())
        except:
            speak("Nothing saved")
        return True

    return False