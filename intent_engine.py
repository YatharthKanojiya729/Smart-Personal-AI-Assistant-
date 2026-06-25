import json
from actions.system_monitor import (
    get_battery_percentage,
    get_cpu_usage,
    get_ram_usage,
    get_running_apps,
    get_internet_speed,
    get_weather,
    get_full_system_status
)
from brain.llm import ask_ai
from brain.assitant import jarvis_response
from actions.tools import TOOLS 
from actions.browser_control import close_tab
from actions.browser_agent import google_search

from actions.system_control import open_app, close_app
from actions.automation import scroll_down, scroll_up


def process_command(command):

    command = command.lower().strip()

    # OPEN CHROME + SEARCH
    if "open chrome and search" in command:

        query = command.split("search")[-1].strip()

        open_app("chrome")

        google_search(query)

        return f"Opening Chrome and searching {query}"

    # OPEN APP
    if command.startswith("open "):

        app = command.replace("open ", "").strip()

        open_app(app)

        return f"Opening {app}"

    # CLOSE APP
    if command.startswith("close "):

        app = command.replace("close ", "").strip()

        close_app(app)

        return f"Closing {app}"

    # SEARCH
    if command.startswith("search "):

        query = command.replace("search ", "").strip()

        google_search(query)

        return f"Searching {query}"

    # BATTERY
    if "battery" in command:

        return get_battery_percentage()

    # CPU
    if "cpu" in command:

        return get_cpu_usage()

    # RAM
    if "ram" in command:

        return get_ram_usage()

    # WEATHER
    if "weather" in command:

        return get_weather()

    # INTERNET
    if "internet" in command:

        return get_internet_speed()

    # RUNNING APPS
    if "running apps" in command:

        return get_running_apps()

    # SYSTEM STATUS
    if "system status" in command:

        return get_full_system_status()

    # SCROLL DOWN
    if "scroll down" in command:

        scroll_down()

        return "Scrolling down"

    # SCROLL UP
    if "scroll up" in command:

        scroll_up()

        return "Scrolling up"

    # TIME
    if "time" in command:

        from datetime import datetime

        current_time = datetime.now().strftime("%I:%M %p")

        return f"The current time is {current_time}"

    # AI CHAT
    return ask_ai(command)


    ...

    # AI fallback

    # return ask_ai(command)

#     prompt = f"""
# You are Jarvis.

# Determine whether the user wants:


# Available tools:
# {list(TOOLS.keys())}


# 1. ACTION
# 2. NORMAL_CHAT

# RULES:

# - ACTION means opening apps, searching, scrolling, closing apps, browser control.
# - NORMAL_CHAT means explanations, guidance, tutorials, conversations, questions.
# - ONLY return JSON for ACTION requests.
# - For NORMAL_CHAT return plain text only.
# - Never return markdown.
# - Never explain JSON.



# Examples:

# User:
# "Open Chrome"

# Reply:
# {{"action":"open_app","app":"chrome"}}


# User:
# "Search Python tutorials"

# Reply:
# {{"action":"google_search","query":"Python tutorials"}}


# User:
# "Scroll down"

# Reply:
# {{"action":"scroll_down"}}


# User:
# "Can you help me install Spotify?"

# Reply:
# Sure. Here are the steps to install Spotify on Windows...


# User:
# "What is Python?"

# Reply:
# Python is a programming language.


# User:
# "How are you?"

# Reply:
# I'm doing great.

# User:
# "Battery percentage"

# Reply:
# {{"action":"battery_status"}}


# User:
# "CPU usage"

# Reply:
# {{"action":"cpu_usage"}}


# User:
# "RAM usage"

# Reply:
# {{"action":"ram_usage"}}


# User:
# "Internet speed"

# Reply:
# {{"action":"internet_speed"}}


# User:
# "Current weather"

# Reply:
# {{"action":"weather"}}


# User:
# "Running apps"

# Reply:
# {{"action":"running_apps"}}


# User:
# "System status"

# Reply:
# {{"action":"system_status"}}


# User: {command}
# """

#     response = ask_ai(prompt).strip()

#     print("AI RESPONSE:", response)


#     # ACTION MODE
   

#     if response.startswith("{"):

#         try:

#             clean_json = response.replace("```json", "")
#             clean_json = clean_json.replace("```", "")
#             clean_json = clean_json.strip()

#             print("CLEAN JSON:", clean_json)

#             data = json.loads(clean_json)

#             action = data.get("action")

            
#             # OPEN APP
           
#             if action == "open_app":

#                 success = open_app(data["app"])

#                 jarvis_response(
#                     action=f"Opening {data['app']}",
#                     success=success
#                 )

#                 return f"Opening {data['app']}"

#            #Battery Status
#             elif action == "battery_status":

#                 return get_battery_percentage() 

#             #CPU Usage
#             elif action == "cpu_usage":

#                 return get_cpu_usage()      
#             #RAM Usage

#             elif action == "ram_usage":

#                 return get_ram_usage() 
            

#             #Internet speed
#             elif action == "internet_speed":

#                 return get_internet_speed()
            
#             #Weather
#             elif action == "weather":

#                 return get_weather()
            
#             #Running apps
#             elif action == "running_apps":

#                 return get_running_apps()
            
#             #System status
#             elif action == "system_status":

#                 return get_full_system_status()
            

#             # GOOGLE SEARCH

            
#             elif action == "google_search":

#                 google_search(data["query"])

#                 jarvis_response(
#                     action=f"Searching {data['query']} on Google",
#                     success=True
#                 )

#                 return f"Searching {data['query']} on Google"

            
#             # SCROLL DOWN
            
#             elif action == "scroll_down":

#                 success = scroll_down()

#                 jarvis_response(
#                     action="Scrolling down",
#                     success=success
#                 )

#                 return "Scrolling down"

           
#             # SCROLL UP
            

#             elif action == "scroll_up":

#                 success = scroll_up()

#                 jarvis_response(
#                     action="Scrolling up",
#                     success=success
#                 )

#                 return "Scrolling up"

           
#             # CLOSE APP
           

#             elif action == "close_app":

#                 close_app(data["app"])

#                 return f"Closing {data['app']}"

           
#             # CLOSE TAB
           

#             elif action == "close_tab":

#                 success = close_tab()

#                 jarvis_response(
#                     action="Closing browser tab",
#                     success=success
#                 )

#                 return "Closing browser tab"
            
                     
#             # GET TIME


#             elif action == "get_time":

#                 from datetime import datetime

#                 current_time = datetime.now().strftime("%I:%M %p")

#                 return f"The current time is {current_time}"

#         except Exception as e:

#             print("JSON ERROR:", e)

#             return "I encountered an error while processing that action."

#     # NORMAL CHAT MODE


#     return response