with tickets as (
    select * from {{ ref('int_tickets_enriched') }}
)

select
    ticket_id,
    subject,
    ticket_type,
    queue,
    priority,
    priority_rank,
    language,
    tag_1,
    tag_2,
    tag_3,
    body_length,
    answer_length,
    ticket_complexity,
    sla_first_response_hours,
    sla_resolution_hours,
    loaded_at,
    current_timestamp() as dbt_updated_at
from tickets
