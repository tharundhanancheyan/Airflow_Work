from datetime import datetime
from airflow.sdk import DAG, task

with DAG(
    dag_id="parallel_pipeline",
    start_date= datetime(2026,12,19),
    schedule=None,
    catchup=False,

) as dag :
    
    @task
    def extract_data():
        print("extracting data")
    @task
    def transform_data():
        print("processsing a data")
    @task
    def load_data():
        print("loaded data successfully")
    A=extract_data()
    B=transform_data()
    C=load_data()
    A >> B
    A >> C
