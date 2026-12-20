
import requests

API_KEY = "YOUR_API_KEY"

city = input("Enter city name: ")

# Get current weather
url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    print("\n--- CURRENT WEATHER ---")
    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Weather:", data["weather"][0]["description"])

    # Get weather forecast
    forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

    forecast_response = requests.get(
        forecast_url, params=params
    )

    if forecast_response.status_code == 200:
        forecast_data = forecast_response.json()

        print("\n--- WEATHER FORECAST ---")

        for item in forecast_data["list"][:5]:
            print("Date and Time:", item["dt_txt"])
            print("Temperature:",
                  item["main"]["temp"], "°C")
            print("Weather:",
                  item["weather"][0]["description"])
            print("----------------------")
    else:
        print("Unable to get forecast.")

else:
    print("City not found or API key is invalid.")
