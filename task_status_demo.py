from datetime import datetime
from airflow.sdk import DAG, task
with DAG(
    dag_id="task_status_demo",
    start_date=datetime(2026,12,20),
    schedule=None,
    catchup=False
) as dag:
   
    @task
    def extract_data():
        print("extracting data")
    @task
    def transform_data():
        print("transform data")
    @task
    def load_data():
        print("loaded a data")

    E=extract_data()
    T=transform_data()
    L=load_data()

    E>>T>>L
