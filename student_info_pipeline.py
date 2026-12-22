from airflow.sdk import DAG
from datetime import datetime 
from airflow.providers.standard.operators.python import PythonOperator
import pendulum
def display_info(name,age,course):
    print("student_info")
    print("student_name:",name)
    print("student_age:",age)
    print("course:",course)

with DAG(
    dag_id="student_id",
    start_date=pendulum.datetime(2026,12,24,tz="Asia/Kolkata"),
    schedule="30 9 * * 1",
    catchup=False,
) as dag:

    display=PythonOperator(
        task_id="task1",
        python_callable=display_info,
        op_args=["tharun",21,"data enginnering "]
        
)

