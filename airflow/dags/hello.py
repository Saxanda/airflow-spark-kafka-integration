from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime

with DAG("hello", start_date=datetime(2024,1,1), schedule="@once", catchup=False) as dag:
    EmptyOperator(task_id="hi")

