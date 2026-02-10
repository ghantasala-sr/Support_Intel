with source as (
    select * from {{ source('raw', 'sla_policies') }}
),

cleaned as (
    select
        policy_id,
        lower(trim(priority)) as priority,
        lower(trim(customer_tier)) as customer_tier,
        first_response_hours,
        resolution_hours,
        loaded_at
    from source
    where policy_id is not null
)

select * from cleaned
