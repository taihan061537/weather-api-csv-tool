import requests
import csv

url = "https://api.open-meteo.com/v1/forecast?latitude=37.9&longitude=139.0&current_weather=true"

response = requests.get(url)
data = response.json()

temperature = data["current_weather"]["temperature"]
windspeed = data["current_weather"]["windspeed"]

with open("weather.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["temperature", "windspeed"])
    writer.writerow([temperature, windspeed])

print("weather.csv を作成しました")