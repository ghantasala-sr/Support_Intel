with source as (
    select * from {{ source('raw', 'customers') }}
),

cleaned as (
    select
        customer_id,
        trim(name) as customer_name,
        lower(trim(email)) as email,
        trim(company) as company,
        trim(industry) as industry,
        lower(trim(tier)) as tier,
        trim(country) as country,
        try_to_timestamp(created_at) as created_at,
        loaded_at
    from source
    where customer_id is not null
)

select * from cleaned
