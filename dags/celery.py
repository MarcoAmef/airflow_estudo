from airflow.sdk import dag, task
from time import sleep

@dag
def celery_dag():

    @task
    def a():
        print("oi debuggando")
        sleep(5)
        print("tchau")
    @task(
            queue="high_cpu"
    )
    def b():
        print("oi debuggando")
        sleep(5)
        print("tchau")

    @task(
            queue="high_cpu"
    )
    def c():
        print("oi debuggando")
        sleep(5)
        print("tchau")

    @task(
            queue="high_cpu"
    )
    def d():
        print("oi debuggando")
        sleep(5)
        print("tchau")

    a() >> [b(), c()] >> d()

celery_dag()