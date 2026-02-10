with source as (
    select * from {{ source('raw', 'agents') }}
),

cleaned as (
    select
        agent_id,
        trim(name) as agent_name,
        lower(trim(email)) as email,
        trim(department) as department,
        trim(skills) as skills,
        try_to_date(hire_date) as hire_date,
        capacity,
        loaded_at
    from source
    where agent_id is not null
)

select * from cleaned
