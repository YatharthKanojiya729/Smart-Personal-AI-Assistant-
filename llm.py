import ollama

messages = [
    {
        "role": "system",
        "content": """
You are Jarvis.
You are smart, calm, human-like and helpful.
Talk naturally like a real assistant.
"""
    }
]

def ask_ai(user_input):

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model="qwen2.5:7b",
        messages=messages
    )

    ai_reply = response["message"]["content"]

    messages.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply