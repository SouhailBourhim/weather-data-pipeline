import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host":     os.getenv("DB_HOST", "localhost"),
    "port":     int(os.getenv("DB_PORT", 5432)),
    "dbname":   os.getenv("DB_NAME", "weather_db"),
    "user":     os.getenv("DB_USER", "souhail"),
    "password": os.getenv("DB_PASSWORD"),
}


def load(clean):
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO weather_facts (city, temp_c, humidity, condition, wind_speed, recorded_at)
            VALUES (%(city)s, %(temp_c)s, %(humidity)s, %(condition)s, %(wind_speed)s, %(recorded_at)s)
            """,
            clean,
        )

        conn.commit()
        cur.close()
        conn.close()
        print(f"Loaded: {clean['city']} @ {clean['recorded_at']}")

    except psycopg2.Error as e:
        raise RuntimeError(f"Database error: {e}") from e


if __name__ == "__main__":
    from pipeline.transform import transform

    fake_raw = {
        "name": "Casablanca",
        "main": {"temp": 305.15, "humidity": 72},
        "weather": [{"main": "Clear"}],
        "wind": {"speed": 4.5},
        "dt": 1716300000,
    }
    load(transform(fake_raw))
