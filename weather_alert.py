import requests

API_KEY = "05af904ce6aeb9676a9d4b4d0cdcc0c9"
CITY = "Kochi"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()


if "main" in data:
    temp = data["main"]["temp"]
    weather = data["weather"][0]["description"]

    print(f"City: {CITY}")
    print(f"Temperature: {temp}°C")
    print(f"Weather: {weather}")

    if temp > 20:
        print("ALERT: Temperature is above 35°C!")
    else:
        print("Temperature is normal.")
else:
    print("API Error:", data["message"])