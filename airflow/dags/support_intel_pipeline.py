from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data-engineering',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'support_intel_pipeline',
    default_args=default_args,
    description='Support Intelligence ELT Pipeline',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['elt'],
) as dag:

    start = BashOperator(
        task_id='start',
        bash_command='echo "Pipeline started"',
    )

    extract = BashOperator(
        task_id='extract_data',
        bash_command='echo "Extracting data..."',
    )

    load = BashOperator(
        task_id='load_to_snowflake',
        bash_command='echo "Loading to Snowflake..."',
    )

    transform = BashOperator(
        task_id='dbt_transform',
        bash_command='echo "Running dbt transformations..."',
    )

    test = BashOperator(
        task_id='data_quality',
        bash_command='echo "Running tests..."',
    )

    end = BashOperator(
        task_id='end',
        bash_command='echo "Pipeline completed"',
    )

    start >> extract >> load >> transform >> test >> end
