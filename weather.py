import requests

def get_weather(city):
    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1}

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not geo_data.get("results"):
            print("City not found!")
            return

        place = geo_data["results"][0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
            "daily": "precipitation_probability_max",
            "forecast_days": 1
        }

        response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        response.raise_for_status()
        data = response.json()

        print("\nWeather Report")
        print("City:", place["name"])
        print("Temperature:", data["current"]["temperature_2m"], "°C")
        print("Chance of Rain:",
              data["daily"]["precipitation_probability_max"][0], "%")
        print("Wind Speed:", data["current"]["wind_speed_10m"], "km/h")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
    except requests.exceptions.ConnectionError:
        print("Internet connection error.")
    except requests.exceptions.RequestException as e:
        print("API error:", e)
    except (KeyError, IndexError, ValueError):
        print("Unable to read weather data.")


if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)