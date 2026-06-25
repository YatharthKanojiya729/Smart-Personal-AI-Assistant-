import subprocess
import os
import pyautogui


import pyautogui
import time
import pygetwindow as gw


def open_app(app):

    pyautogui.press("win")

    time.sleep(1)

    pyautogui.write(app, interval=0.05)

    time.sleep(1)

    pyautogui.press("enter")

    time.sleep(3)

    windows = gw.getAllTitles()

    for window in windows:

        if app.lower() in window.lower():

            return True

    return False


def close_app(app_name):

    app_name = app_name.lower()

    apps = {

        "chrome": "chrome.exe",
        "spotify": "spotify.exe",
        "code": "Code.exe",
        "notepad": "notepad.exe"

    }

    if app_name in apps:

        os.system(f"taskkill /f /im {apps[app_name]}")

        print(f"Closing {app_name}")

    else:

        print("Unknown app")

def scroll_down():

    pyautogui.scroll(-500)

    return True


def scroll_up():

    pyautogui.scroll(500)

    return True
