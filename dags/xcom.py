from airflow.sdk import dag, task, Context
from typing import Any, Dict
@dag
def xcom_dag():
    # PRIMEIRA FORMA DE FAZER
    # @task
    # def t1(context: Context):
    #     val = 42
    #     context['ti'].xcom_push(key='my_key', value=val)
    # @task
    # def t2(context: Context):
    #     val = context['ti'].xcom_pull(task_ids='t1', key='my_key')
    #     print(val)
    
    # SEGUNDA FORMA DE FAZER (MAIS FÁCIL, ESSA FORMA É PARA UM VALOR)
    # @task
    # def t1() -> int:
    #     val = 42
    #     return val # xcom_push(key='return_valeue', valeu=val)
    
    # @task
    # def t2(val: int):
    #     print(val)

    # val = t1()
    # t2(val)

    # AINDA A SEGUNDA FORMA DE FAZER PORÉM AGORA PASSANDO MAIS VALORES DE UMA VEZ SÓ
    @task
    def t1() -> Dict[str, Any]:
        my_val = 42
        my_sentence = "Hello World!"
        return {
            "my_val": my_val,
            "my_sentence": my_sentence
        }
    
    @task
    def t2(data: Dict[str, Any]):
        print(data["my_val"])
        print(data["my_sentence"])
    
    val = t1()
    t2(val)

xcom_dag()