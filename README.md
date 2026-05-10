# Weather Data Pipeline

An end-to-end data engineering pipeline that fetches hourly weather data from the OpenWeatherMap API, transforms it, and loads it into PostgreSQL — orchestrated by Apache Airflow and visualized in Metabase.

## Architecture

```
OpenWeatherMap API
       │
  pipeline/ingest.py      ← fetch raw JSON
       │
  pipeline/transform.py   ← Kelvin→Celsius, parse timestamps
       │
  pipeline/load.py        ← insert into PostgreSQL
       │
  PostgreSQL (Docker)
       │
  Metabase dashboard
```

Orchestration is handled by the `dags/weather_dag.py` Airflow DAG, which runs the three steps hourly using `PythonOperator` and passes data between tasks via XCom.

## Project Structure

```
weather-data-pipeline/
├── pipeline/               # Core ETL logic
│   ├── ingest.py
│   ├── transform.py
│   └── load.py
├── dags/                   # Airflow DAG
│   └── weather_dag.py
├── scripts/                # One-off utilities
│   ├── init_db.py          # Create the weather_facts table
│   └── main.py             # Run the pipeline manually (no Airflow)
├── config/                 # Airflow config
├── plugins/                # Airflow plugins (empty)
├── docker-compose.yaml     # Airflow + PostgreSQL stack
├── requirements.txt
├── .env.example
└── README.md
```

## Database Schema

Table: `weather_facts`

| Column       | Type         | Description                  |
|--------------|--------------|------------------------------|
| id           | SERIAL PK    | Auto-increment               |
| city         | VARCHAR(100) | City name                    |
| temp_c       | FLOAT        | Temperature in Celsius       |
| humidity     | INT          | Humidity percentage          |
| condition    | VARCHAR(50)  | Weather condition (e.g. Rain)|
| wind_speed   | FLOAT        | Wind speed in m/s            |
| recorded_at  | TIMESTAMP    | Observation time (UTC)       |
| created_at   | TIMESTAMP    | Row insertion time           |

## Setup

### 1. Clone and configure

```bash
git clone https://github.com/SouhailBourhim/weather-data-pipeline.git
cd weather-data-pipeline
cp .env.example .env
# Fill in your API_KEY and DB_PASSWORD in .env
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the stack

```bash
docker compose up -d
```

This starts PostgreSQL and the full Airflow cluster (scheduler, worker, API server).

### 4. Initialize the database

```bash
python scripts/init_db.py
```

### 5. Run manually (without Airflow)

```bash
python scripts/main.py
```

### 6. Access Airflow UI

Open `http://localhost:8080` — default credentials: `airflow / airflow`.

Enable the `weather_pipeline` DAG to start the hourly schedule.

## Stack

- **Python 3** — pipeline logic
- **Apache Airflow 3** — orchestration
- **PostgreSQL 16** — data storage
- **Metabase** — visualization
- **Docker Compose** — local infrastructure
- **OpenWeatherMap API** — data source
