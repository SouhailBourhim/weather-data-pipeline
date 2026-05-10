import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
CITY = "Casablanca"


def fetch():
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        raise Exception(f"API error: {data.get('message')}")

    print(f"Fetched weather data for {CITY}")
    return data


if __name__ == "__main__":
    print(fetch())
