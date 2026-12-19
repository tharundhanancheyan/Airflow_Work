from datetime import datetime
from airflow.sdk import DAG, task

with DAG(
   dag_id="data_pipeline",
   start_date=datetime(2026,12,19),
   schedule=None,
   catchup=False, 
) as dag:
    @task
    def extract_data():
        print("extracting a data from source ")

    @task
    def transform_data():
        print("processing a data")

    @task
    def load_data():
        print("load a data")

    extract=extract_data()
    transform=transform_data()
    load=load_data()

    extract >> transform >> load
