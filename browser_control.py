import webbrowser
import pyautogui
from voice.tts import speak
from brain.responses import get_response

def search_google(query):

   
    webbrowser.open()

    print(f"Searching Google for: {query}")

import pyautogui
from voice.tts import speak
from brain.responses import get_response


def close_tab():
    speak(get_response("close_tab"))
    pyautogui.hotkey("ctrl", "w")