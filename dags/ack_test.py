
from datetime import datetime
import time

from airflow.sdk import dag, task


@dag(
    dag_id="celery_worker_baseline_test",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["celery", "lab-test"],
)
def celery_worker_baseline_test():

    @task
    def task_1():
        print("TASK 1 STARTED")
        time.sleep(10)
        print("TASK 1 COMPLETED")

    @task
    def task_2():
        print("TASK 2 STARTED")
        time.sleep(180)
        print("TASK 2 COMPLETED")

    @task
    def task_3():
        print("TASK 3 STARTED")
        time.sleep(10)
        print("TASK 3 COMPLETED")

    first = task_1()
    second = task_2()
    third = task_3()

    first >> second >> third


celery_worker_baseline_test()
