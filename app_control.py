import pyautogui
from voice.tts import speak
from brain.responses import get_response


def close_app():
    speak(get_response("close_app"))
    pyautogui.hotkey("alt", "f4")