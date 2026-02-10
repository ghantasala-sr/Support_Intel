from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data-engineering',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'support_intel_elt_pipeline',
    default_args=default_args,
    description='Full ELT pipeline for Support Intelligence Platform',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['elt', 'support-intel', 'dbt'],
) as dag:

    # Task 1: Load data from Azure to Snowflake
    load_tickets = SnowflakeOperator(
        task_id='load_tickets',
        snowflake_conn_id='snowflake_default',
        sql="""
            COPY INTO RAW.TICKETS (
                ticket_id, subject, body, answer, ticket_type,
                queue, priority, language,
                tag_1, tag_2, tag_3, tag_4, tag_5, tag_6, tag_7, tag_8
            )
            FROM @RAW.azure_stage/tickets/tickets.csv 
            FILE_FORMAT = (TYPE='CSV' FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1)
            FORCE = TRUE;
        """,
    )

    load_customers = SnowflakeOperator(
        task_id='load_customers',
        snowflake_conn_id='snowflake_default',
        sql="""
            COPY INTO RAW.CUSTOMERS (
                customer_id, name, email, company, industry,
                tier, country, created_at
            )
            FROM @RAW.azure_stage/customers/customers.csv 
            FILE_FORMAT = (TYPE='CSV' FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1)
            FORCE = TRUE;
        """,
    )

    # Task 2: Run dbt models
    dbt_run_staging = BashOperator(
        task_id='dbt_run_staging',
        bash_command='cd /opt/airflow/dbt && dbt run --select staging',
    )

    dbt_run_intermediate = BashOperator(
        task_id='dbt_run_intermediate',
        bash_command='cd /opt/airflow/dbt && dbt run --select intermediate',
    )

    dbt_run_marts = BashOperator(
        task_id='dbt_run_marts',
        bash_command='cd /opt/airflow/dbt && dbt run --select marts',
    )

    # Task 3: Run dbt tests
    dbt_test = BashOperator(
        task_id='dbt_test',
        bash_command='cd /opt/airflow/dbt && dbt test',
    )

    # Task 4: Data quality check
    data_quality_check = SnowflakeOperator(
        task_id='data_quality_check',
        snowflake_conn_id='snowflake_default',
        sql="""
            SELECT 
                CASE WHEN COUNT(*) > 0 THEN 'PASS' ELSE 'FAIL' END as status
            FROM SUPPORT_INTEL.STAGING_MARTS.FCT_TICKETS;
        """,
    )

    # Define dependencies
    [load_tickets, load_customers] >> dbt_run_staging
    dbt_run_staging >> dbt_run_intermediate >> dbt_run_marts >> dbt_test >> data_quality_check
