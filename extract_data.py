from datetime import datetime
from airflow.sdk import DAG, task 
with DAG (
 dag_id="extract_data",
 start_date=datetime(2026,12,19),
 schedule=None,
 catchup=False,
) as dag:
   
    @task
    def say_extract_data():
           print("Data extraction started!")

    say_extract_data()
