import pendulum
from datetime import datetime 
from airflow.sdk import DAG, task 
with DAG(
    dag_id="timezone_pipeline",
    start_date=pendulum.datetime(2026,12,22,tz="Asia/Kolkata"),
    schedule="30 7 * * *",
    catchup=False
) as dag:
    @task
    def extract_data():
        print("extracting data")

    @task
    def transform_data():
        print("processing data")
    @task
    def load_data():
        print("load data")

    E=extract_data()
    T=transform_data()
    L=load_data()
    E>>T>>L
