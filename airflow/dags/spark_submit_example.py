from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime

with DAG(
        dag_id="spark_submit_example",
        start_date=datetime(2025, 1, 1),
        schedule=None,
        catchup=False,
        tags=["spark"],
) as dag:
    run_spark = SparkSubmitOperator(
        task_id="run_spark_job",
        application="/opt/shared/jars/ShowRow.jar",
        conn_id="spark_default",           # set in Airflow Connections
        java_class="com.example.MyJob",
        verbose=True,
         
        deploy_mode="client", #"cluster",
          
            conf={
                "spark.hadoop.fs.defaultFS": "file:///",
                "spark.driver.bindAddress": "0.0.0.0",
                "spark.executor.memory": "512m"
            },
            env_vars={
                "SPARK_NO_DAEMONIZE": "true",
                "HOME": "/tmp/myuser",
                "USER": "myuser",
                "SPARK_SUBMIT_OPTS": "-Dspark.jars.ivy=/tmp/myuser/.ivy2 -Divy.home=/tmp/myuser/.ivy2"
            }
        
    )
