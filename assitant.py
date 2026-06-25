import ollama
from voice.tts import speak


SYSTEM_PROMPT = """
You are Jarvis, a futuristic AI assistant.

Reply naturally in short sentences.
"""


def jarvis_response(action, success=True):

    status = "successful" if success else "failed"

    prompt = f"""
    Action: {action}
    Status: {status}
    """

    response = ollama.chat(

        model="qwen2.5:7b",

        messages=[

            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },

            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    reply = response["message"]["content"]

    print(reply)

    speak(reply)