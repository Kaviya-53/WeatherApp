
import os
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_KEY")


# Current weather function
def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("City not found!")
            return

        if response.status_code == 401:
            print("Invalid API key!")
            return

        response.raise_for_status()
        data = response.json()

        print("\n----- WEATHER REPORT -----")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    except requests.exceptions.RequestException:
        print("Network error! Please check your internet connection.")


# Five-day forecast function
def get_forecast(city):
    url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 401:
            print("Invalid API key!")
            return

        if response.status_code == 404:
            print("City not found!")
            return

        response.raise_for_status()
        data = response.json()

        print("\n===== 5 DAY WEATHER FORECAST =====")

        shown_dates = set()

        for item in data["list"]:
            date = item["dt_txt"].split(" ")[0]

            if date not in shown_dates:
                shown_dates.add(date)

                print("\nDate:", date)
                print("Temperature:", item["main"]["temp"], "°C")
                print("Weather:", item["weather"][0]["description"])

                if len(shown_dates) == 5:
                    break

    except requests.exceptions.RequestException:
        print("Unable to get forecast. Check your internet connection.")


# Main program
print("===== WEATHER APP =====")

if API_KEY:
    while True:
        city = input("\nEnter city name (or type exit): ")

        if city.lower() == "exit":
            print("Thank you for using Weather App!")
            break

        if not city.strip():
            print("Please enter a city name.")
            continue

        get_weather(city)
        get_forecast(city)

else:
    print("API key not found. Check your .env file.")
