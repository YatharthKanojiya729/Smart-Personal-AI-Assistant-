import random

RESPONSES = {

    "close_tab": [
        "Closing the tab sir.",
        "Done sir.",
        "Tab closed successfully.",
        "As you wish sir.",
        "Okay sir."
    ],

    "scroll_down": [
        "Scrolling down sir.",
        "Done.",
        "Moving down."
    ],

    "scroll_up": [
        "Scrolling up sir.",
        "Done sir."
    ],

    "open_app": [
        "Opening it sir.",
        "Right away.",
        "Done."
    ],

    "close_app": [
        "Closing the application sir.",
        "Done sir.",
        "Application closed."
    ]
}


def get_response(action):
    return random.choice(
        RESPONSES.get(action, ["Done sir."])
    )