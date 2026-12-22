from datetime import datetime
from airflow.sdk import DAG, task
with DAG(
    dag_id="ETL_1",
    start_date=datetime(2026,12,19),
    schedule=None,
    catchup=False,
) as dag:
    @task
    def extract_data():
         data=[1,2,3,4,5]
         return data
    @task
    def transform_data(data):
        result=[x * 2 for x in data]
        print("tranformed data:",result)
        return result
    @task
    def load_data(data):
        print("final data", data)
    extract=extract_data()
    transform=transform_data(extract)
    load=load_data(transform)
