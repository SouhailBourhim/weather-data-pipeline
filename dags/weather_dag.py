import os
import sys
from datetime import datetime, timedelta

from airflow import DAG  # type: ignore
from airflow.operators.python import PythonOperator  # type: ignore

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipeline.ingest import fetch
from pipeline.transform import transform
from pipeline.load import load

default_args = {
    "owner":       "souhail",
    "retries":     1,
    "retry_delay": timedelta(minutes=5),
}


def run_fetch(**context):
    raw = fetch()
    context["ti"].xcom_push(key="raw", value=raw)


def run_transform(**context):
    raw = context["ti"].xcom_pull(key="raw", task_ids="fetch")
    clean = transform(raw)
    context["ti"].xcom_push(key="clean", value=clean)


def run_load(**context):
    clean = context["ti"].xcom_pull(key="clean", task_ids="transform")
    load(clean)


with DAG(
    dag_id="weather_pipeline",
    default_args=default_args,
    description="Hourly weather data pipeline",
    schedule_interval="@hourly",
    start_date=datetime(2026, 1, 1),
    catchup=False,
) as dag:

    t1 = PythonOperator(task_id="fetch",     python_callable=run_fetch,     provide_context=True)
    t2 = PythonOperator(task_id="transform", python_callable=run_transform, provide_context=True)
    t3 = PythonOperator(task_id="load",      python_callable=run_load,      provide_context=True)

    t1 >> t2 >> t3  # type: ignore
