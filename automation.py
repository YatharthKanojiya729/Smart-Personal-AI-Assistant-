import pyautogui
from voice.tts import speak
from brain.responses import get_response
import time


def type_text(text):

    pyautogui.write(text, interval=0.05)


def press_enter():

    pyautogui.press("enter")


def click(x, y):

    pyautogui.click(x, y)


def hotkey(ctrl, key):

    pyautogui.hotkey(ctrl, key)

def scroll_down():
    speak(get_response("scroll_down"))
    pyautogui.scroll(-500)


def scroll_up():
    speak(get_response("scroll_up"))
    pyautogui.scroll(500)