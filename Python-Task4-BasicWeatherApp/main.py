
import requests

print("===== WEATHER APP =====")

city = input("Enter city name: ")

try:
    # Get city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=10
    )
    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if "results" not in geo_data:
        print("City not found. Please try again.")

    else:
        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]


        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
            },
            timeout=10
        )
        weather_response.raise_for_status()

        weather = weather_response.json()["current"]

        print("\nCity:", location["name"])
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")

except requests.exceptions.RequestException:
    print("Unable to connect to the weather service.")
except (KeyError, IndexError):
    print("Weather information is currently unavailable.")
    
print("\nThank you for using Weather App!")
