from airflow.sdk import DAG, task
from datetime import datetime

with DAG(
    dag_id="daily_pipeline",
    start_date=datetime(2026,12,20),
    schedule="@daily",
    catchup=False,
) as dag:
    @task
    def extract_data():
        print("extracting data")
    @task
    def transform_data():
        print("processing data")
    @task
    def load_data():
        print("loading_data")
    E=extract_data()
    T=transform_data()
    L=load_data()
    E>>T>>L
