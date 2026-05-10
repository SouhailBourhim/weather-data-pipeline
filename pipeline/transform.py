from datetime import datetime


def transform(raw):
    clean = {
        "city":        raw["name"],
        "temp_c":      round(raw["main"]["temp"] - 273.15, 2),
        "humidity":    raw["main"]["humidity"],
        "condition":   raw["weather"][0]["main"],
        "wind_speed":  raw.get("wind", {}).get("speed"),
        "recorded_at": datetime.utcfromtimestamp(raw["dt"]),
    }

    print(f"Transformed: {clean['city']} {clean['temp_c']}C, {clean['condition']}")
    return clean


if __name__ == "__main__":
    fake_raw = {
        "name": "Casablanca",
        "main": {"temp": 305.15, "humidity": 72},
        "weather": [{"main": "Clear"}],
        "wind": {"speed": 4.5},
        "dt": 1716300000,
    }
    print(transform(fake_raw))
