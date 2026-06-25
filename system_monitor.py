import psutil
import speedtest
import requests
import subprocess



# BATTERY


def get_battery_percentage():

    battery = psutil.sensors_battery()

    if battery:

        return f"Battery is at {battery.percent}%"

    return "Battery information unavailable"



# CPU USAGE


def get_cpu_usage():

    cpu = psutil.cpu_percent(interval=1)

    return f"CPU usage is {cpu}%"


# RAM USAGE


def get_ram_usage():

    ram = psutil.virtual_memory()

    return f"RAM usage is {ram.percent}%"



# RUNNING APPS


def get_running_apps():

    apps = []

    for proc in psutil.process_iter(['name']):

        try:

            name = proc.info['name']

            if name:

                apps.append(name)

        except:
            pass

    unique_apps = list(set(apps))

    top_apps = unique_apps[:15]

    return "Running apps are: " + ", ".join(top_apps)



# INTERNET SPEED


def get_internet_speed():

    st = speedtest.Speedtest()

    download_speed = st.download() / 1_000_000
    upload_speed = st.upload() / 1_000_000

    return (
        f"Download speed is {download_speed:.2f} Mbps "
        f"and upload speed is {upload_speed:.2f} Mbps"
    )



# WEATHER


def get_weather(city="Jodhpur"):

    api_key = "YOUR_OPENWEATHER_API_KEY"

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url).json()

    if response.get("main"):

        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]

        return f"The weather in {city} is {desc} with {temp}°C"

    else:
        
        return "Unable to fetch weather"



# SYSTEM STATUS


def get_full_system_status():

    battery = get_battery_percentage()
    cpu = get_cpu_usage()
    ram = get_ram_usage()

    return f"{battery}. {cpu}. {ram}."