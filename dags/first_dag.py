from datetime import datetime, timezone

from airflow.sdk import dag, task


@dag(
    dag_id="first_git_sync_dag",
    description="First DAG deployed through Git-Sync",
    start_date=datetime(2026, 12, 10, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["git-sync", "test"],
)
def first_git_sync_dag():

    @task
    def print_message():
        print("Hello! This DAG was synchronized from Git.")
        print("Airflow 3.4.0 - CeleryExecutor")

    print_message()


first_git_sync_dag()