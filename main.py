from speech import listen, speak

from commands.web import handle_web
from commands.system import handle_system
from commands.media import handle_media
from commands.memory import handle_memory
from commands.info import handle_info

speak("Jarvis Pro started. Say Jarvis to activate.")

active = False

while True:
    query = listen()

    if not query:
        continue

    print("Heard:", query)

    # Wake word
    if "jarvis" in query:
        active = True
        speak("Listening")

    elif active:

        if "sleep" in query:
            active = False
            speak("Going to sleep")

        else:
            handled = (
                handle_web(query) or
                handle_system(query) or
                handle_media(query) or
                handle_memory(query) or
                handle_info(query)
            )

            if not handled:
                speak("Command not recognized")