# dags/debug_env.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import os
from airflow.configuration import conf

def show():
    print("ENV AIRFLOW__SDK__EXECUTION_API_BASE_URL =", os.getenv("AIRFLOW__SDK__EXECUTION_API_BASE_URL"))
    print("ENV AIRFLOW__WEBSERVER__BASE_URL =", os.getenv("AIRFLOW__WEBSERVER__BASE_URL"))
    print("[sdk] execution_api_base_url =", conf.get("sdk", "execution_api_base_url"))
    print("[webserver] base_url =", conf.get("webserver", "base_url"))

with DAG("debug_env", start_date=datetime(2024,1,1), schedule=None, catchup=False) as dag:
    PythonOperator(task_id="show", python_callable=show)