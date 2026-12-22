from datetime import datetime, timedelta
from airflow.sdk import DAG, task
import pendulum

with DAG(
    dag_id="retry_pipeline",
    start_date=pendulum.datetime(2026,12,22,tz="Asia/Kolkata"),
    schedule="30 5 * * 7",
    catchup=False
) as dag:
    @task(retries=3, retry_delay=timedelta(seconds=10))
    def extract_data():
        print("extracting data")
    @task
    def transform_data():
        print("processing data")
    @task
    def load_data():
        print("load a data")

    E=extract_data()
    T=transform_data()
    L=load_data()
 

    E>>T>>L
