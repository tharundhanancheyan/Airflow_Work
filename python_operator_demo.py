from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import DAG, task 
from datetime import datetime, timedelta
import pendulum

def extracting():
    print("extracing data from api")
def transforming():
    print("processing a data from extracting ")
def loading():
    print("load a transformed data")

with DAG(
    dag_id="demo_python_operator",
    start_date=pendulum.datetime(2026,12,22,tz="Asia/Kolkata"),
    schedule="30 16 * * 2",
    catchup=False,
) as dag:

    extract=PythonOperator(
        task_id="extract",
        python_callable=extracting
    )

    transform=PythonOperator(
        task_id="transform",
        python_callable=transforming
    )

    load=PythonOperator(
        task_id="load",
        python_callable=loading
    )

    extract>>transform>>load
