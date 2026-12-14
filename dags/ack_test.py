
from datetime import datetime, timedelta
import logging
import time

from airflow.sdk import dag, task


@dag(
    dag_id="celery_worker_baseline_test",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    default_args={
        "retries": 0,
    },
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
        logger = logging.getLogger("airflow.task")
        duration = 480  # 8 dakika

        logger.info("ACK timeout test started.")
        logger.info("Task will run for %s seconds.", duration)

        for elapsed in range(0, duration, 30):
            logger.info("Task running: %s / %s seconds", elapsed, duration)
            time.sleep(30)

        logger.info("ACK timeout test completed.")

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
