with tickets as (
    select * from {{ ref('fct_tickets') }}
)

select
    queue,
    priority,
    ticket_type,
    language,
    count(*) as ticket_count,
    count(case when ticket_complexity = 'short' then 1 end) as short_tickets,
    count(case when ticket_complexity = 'medium' then 1 end) as medium_tickets,
    count(case when ticket_complexity = 'long' then 1 end) as long_tickets,
    round(avg(body_length), 0) as avg_body_length,
    round(avg(answer_length), 0) as avg_answer_length,
    current_timestamp() as dbt_updated_at
from tickets
group by 1, 2, 3, 4
