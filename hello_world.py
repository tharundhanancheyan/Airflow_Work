
from datetime import datetime

from airflow.sdk import DAG, task


with DAG(
    dag_id="hello_world",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    @task
    def say_hello():
        print("Hello! My first Airflow DAG")

    say_hello()
