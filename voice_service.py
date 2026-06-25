from voice.stt import listen
from voice.tts import speak

from brain.intent_engine import process_command


def start_voice_service():

    print("Voice Service Started")

    while True:

        user_input = listen()

        if not user_input:
            continue

        print("USER:", user_input)

        response = process_command(user_input)

        if response:

            print("JARVIS:", response)

            speak(response)