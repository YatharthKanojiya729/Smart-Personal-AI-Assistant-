from brain.intent_engine import process_command
from brain.llm import ask_ai

from voice.stt import listen
from voice.tts import speak

print("Jarvis Started...")

while True:

    user_input = listen()

    if user_input == "":
        continue

    if user_input.lower() == "exit":
        break

    handled = process_command(user_input)

    # print("RESULT:", handled)

    if handled:

        print("Jarvis:", handled)
        speak(handled)

    else:

        response = ask_ai(user_input)

        if response.strip().startswith("{"):
            continue

        print("Jarvis:", response)

        speak(response)