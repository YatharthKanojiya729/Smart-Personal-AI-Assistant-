import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from voice.stt import listen
from flask import Flask, request
from flask_cors import CORS
from supabase import create_client, Client
from backend.voice_service import start_voice_service
import threading
from brain.router import route_request

app = Flask(__name__)
CORS(app)

url = "https://bmicmpxwnzhscoisxmgn.supabase.co"

key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJtaWNtcHh3bnpoc2NvaXN4bWduIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzgzOTg1MjYsImV4cCI6MjA5Mzk3NDUyNn0.a1KmWubiN7Z3B1EAn4ilCQie6n6hj8BpAQf4PHTeUc0"

supabase: Client = create_client(url, key)
@app.route("/listen", methods=["GET"])
def listen_route():

    print("VOICE API CALLED")

    text = listen()

    print("VOICE RESULT:", text)

    return {
        "text": text
    }
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data["message"]

    if not user_message.strip():
        return {
            "reply": "Please say something."
        }

    router_result = route_request(user_message, supabase)

    return {
        "reply": router_result["reply"]
    }

# voice_thread = threading.Thread(
#     target=start_voice_service,
#     daemon=True
# )

# voice_thread.start()


if __name__ == "__main__":
    app.run(port=5000)

@app.route("/history", methods=["GET"])
def history():

    chats = (
        supabase.table("memories")
        .select("*")
        .order("id", desc=True)
        .limit(50)
        .execute()
    )

    return {
        "history": chats.data
    }