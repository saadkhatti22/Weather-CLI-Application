import requests
import json

class WeatherApp:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        try:
            params = {"q": city, "appid": self.api_key, "units": "metric"}
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            return data
        except Exception as e:
            print(f"Error fetching weather data: {e}")
            return None

    def display_weather(self, data):
        if not data:
            print("Weather data not found.")
            return

        city_name = data.get("name")
        main = data.get("main", {})
        weather = data.get("weather", [{}])[0]
        wind = data.get("wind", {})

        print(f"\n🌆 City: {city_name}")
        print(f"🌡️ Temperature: {main.get('temp')} °C")
        print(f"💧 Humidity: {main.get('humidity')}%")
        print(f"🌤️ Condition: {weather.get('description').title()}")
        print(f"💨 Wind Speed: {wind.get('speed')} m/s")
        print(f"📈 Pressure: {main.get('pressure')} hPa")

    def save_to_file(self, data, filename="weather_data.json"):
        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=4)
            print(f"\n✅ Weather data saved successfully in {filename}")
        except Exception as e:
            print(f"Error saving file: {e}")


def main():
    api_key = "maine api key nahi lagayi kyun ke github par problem aati hai isse"
    app = WeatherApp(api_key)
    print("Welcome To Saad's CLI Weather App \n")

    city = input("Enter city name: ")
    data = app.get_weather(city)
    app.display_weather(data)
  
    if data:
        app.save_to_file(data)
    print("\nDeveloped By Saad Khatti")

if __name__ == "__main__":
    main()