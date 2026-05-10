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


def init_database():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS weather_facts (
            id          SERIAL PRIMARY KEY,
            city        VARCHAR(100) NOT NULL,
            temp_c      FLOAT        NOT NULL,
            humidity    INT          NOT NULL,
            condition   VARCHAR(50)  NOT NULL,
            wind_speed  FLOAT,
            recorded_at TIMESTAMP    NOT NULL,
            created_at  TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Database initialized successfully.")


if __name__ == "__main__":
    init_database()
