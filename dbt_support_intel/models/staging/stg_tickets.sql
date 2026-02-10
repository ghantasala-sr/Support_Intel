with source as (
    select * from {{ source('raw', 'tickets') }}
),

cleaned as (
    select
        ticket_id,
        trim(subject) as subject,
        trim(body) as body,
        trim(answer) as answer,
        lower(trim(ticket_type)) as ticket_type,
        trim(queue) as queue,
        lower(trim(priority)) as priority,
        lower(trim(language)) as language,
        trim(tag_1) as tag_1,
        trim(tag_2) as tag_2,
        trim(tag_3) as tag_3,
        length(body) as body_length,
        length(answer) as answer_length,
        loaded_at
    from source
    where ticket_id is not null
)

select * from cleaned
