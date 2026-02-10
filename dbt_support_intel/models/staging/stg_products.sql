with source as (
    select * from {{ source('raw', 'products') }}
),

cleaned as (
    select
        product_id,
        trim(name) as product_name,
        trim(category) as category,
        trim(version) as version,
        try_to_date(release_date) as release_date,
        lower(trim(status)) as status,
        loaded_at
    from source
    where product_id is not null
)

select * from cleaned
