from actions.system_control import open_app, close_app
from actions.browser_agent import google_search
from actions.automation import scroll_down, scroll_up


TOOLS = {

    "open_app": {
        "function": open_app,
        "description": "Open a desktop application"
    },

    "close_app": {
        "function": close_app,
        "description": "Close a desktop application"
    },

    "google_search": {
        "function": google_search,
        "description": "Search something on Google"
    },

    "scroll_down": {
        "function": scroll_down,
        "description": "Scroll the screen down"
    },

    "scroll_up": {
        "function": scroll_up,
        "description": "Scroll the screen up"
    }

}