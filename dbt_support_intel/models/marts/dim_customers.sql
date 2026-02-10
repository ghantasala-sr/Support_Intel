with customers as (
    select * from {{ ref('stg_customers') }}
)

select
    customer_id,
    customer_name,
    email,
    company,
    industry,
    tier,
    country,
    created_at,
    case 
        when tier = 'enterprise' then 1
        when tier = 'professional' then 2
        when tier = 'starter' then 3
        else 4
    end as tier_rank,
    current_timestamp() as dbt_updated_at
from customers
