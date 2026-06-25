import speech_recognition as sr

recognizer = sr.Recognizer()

def listen():

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=None
            )

        print("Processing...")

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        print("You:", text)

        return text.lower()

    except Exception as e:

        print("ERROR:", e)

        return ""