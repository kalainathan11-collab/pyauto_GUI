import pyautogui
from datetime import datetime
#from time import sleep, time
from pathlib import Path
import sys
import time
import pyautogui

import pyperclip
import pyautogui

pyautogui.FAILSAFE = True  # Enable fail-safe feature to stop the script by moving the mouse to a corner
pyautogui
def handle_uncaught_exception(exception_type, exception, traceback):
	if issubclass(exception_type, KeyboardInterrupt):
		print("Automation cancelled.")
		return
	sys.__excepthook__(exception_type, exception, traceback)


sys.excepthook = handle_uncaught_exception

now = datetime.now()
date_time = now.strftime("%Y-%m-%d %H:%M:%S")
current_date = now.strftime("%Y-%m-%d")
filename_timestamp = now.strftime("%Y-%m-%d_%H-%M-%S")
notepad_filename = f"Weather_{filename_timestamp}.txt"
screenshot_filename = f"Screenshot_{current_date}.png"
print("open the browser")
pyautogui.hotkey('win')
time.sleep(5)
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(5)
pyautogui.write("https://www.accuweather.com/en/in/bengaluru/204108/weather-forecast/204108 ")
pyautogui.press("enter")    
time.sleep(5)


#import pyautogui
#print(pyautogui.position())
pyautogui.moveTo(500, 500)
pyautogui.scroll(-600)

time.sleep(2)

import requests

url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=12.9716"
    "&longitude=77.5946"
    "&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
)

response = requests.get(url, timeout=10)
response.raise_for_status()

current_weather = response.json()["current"]

print("Temperature:", current_weather["temperature_2m"], "C")
print("Humidity:", current_weather["relative_humidity_2m"], "%")
print("Wind speed:", current_weather["wind_speed_10m"], "km/h")
print("Observed at:", current_weather["time"])
temperature = current_weather["temperature_2m"]
humidity = current_weather["relative_humidity_2m"]
wind_speed = current_weather["wind_speed_10m"]
observed_at = current_weather["time"]

report = (
    f"Bengaluru Weather Report\n\n"
    f"Temperature: {temperature} C\n"
    f"Humidity: {humidity}%\n"
    f"Wind speed: {wind_speed} km/h\n"
    f"Observed at: {observed_at}\n\n"
    f"Report generated on: {date_time}"
)

pyperclip.copy(report)
pyautogui.hotkey("win")
time.sleep(1)
pyautogui.write("notepad")
pyautogui.press("enter")
time.sleep(2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1)
pyautogui.hotkey("ctrl", "s")
time.sleep(2)
report_path = Path.cwd() / notepad_filename
pyautogui.write(str(report_path))
pyautogui.press("enter")
print(f"Report saved to: {report_path}")
