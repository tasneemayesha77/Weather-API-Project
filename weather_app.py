
import urllib.request
import json

# Open-Meteo API endpoint
url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=12.9141"
    "&longitude=74.8560"
    "&current=temperature_2m,relative_humidity_2m,"
    "apparent_temperature,wind_speed_10m,weather_code"
    "&timezone=auto"
)

try:
    # Send API request
    response = urllib.request.urlopen(url)

    # Read and process JSON response
    data = json.loads(response.read().decode("utf-8"))

    # Extract current weather information
    weather = data["current"]

    # Display results
    print("\n===== WEATHER INFORMATION =====")
    print("Location: Mangaluru")
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Feels Like:", weather["apparent_temperature"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")
    print("Weather Code:", weather["weather_code"])
    print("Last Updated:", weather["time"])
    print("===============================\n")

except Exception as e:
    print("Error fetching weather data:", e)
