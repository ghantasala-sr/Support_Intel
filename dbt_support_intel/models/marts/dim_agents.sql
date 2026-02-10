with agents as (
    select * from {{ ref('stg_agents') }}
)

select
    agent_id,
    agent_name,
    email,
    department,
    skills,
    hire_date,
    capacity,
    datediff('day', hire_date, current_date()) as tenure_days,
    current_timestamp() as dbt_updated_at
from agents
