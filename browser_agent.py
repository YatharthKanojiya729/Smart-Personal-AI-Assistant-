import webbrowser
import time

from actions.automation import type_text, press_enter


def google_search(query):

    webbrowser.open("https://www.google.com")

    time.sleep(3)

    type_text(query)

    press_enter()