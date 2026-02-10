with tickets as (
    select * from {{ ref('stg_tickets') }}
),

sla_policies as (
    select * from {{ ref('stg_sla_policies') }}
),

enriched as (
    select
        t.ticket_id,
        t.subject,
        t.body,
        t.answer,
        t.ticket_type,
        t.queue,
        t.priority,
        t.language,
        t.tag_1,
        t.tag_2,
        t.tag_3,
        t.body_length,
        t.answer_length,
        s.first_response_hours as sla_first_response_hours,
        s.resolution_hours as sla_resolution_hours,
        case 
            when t.priority = 'high' then 1
            when t.priority = 'medium' then 2
            else 3
        end as priority_rank,
        case
            when t.body_length < 100 then 'short'
            when t.body_length < 500 then 'medium'
            else 'long'
        end as ticket_complexity,
        t.loaded_at
    from tickets t
    left join sla_policies s
        on t.priority = s.priority
        and s.customer_tier = 'starter'
)

select * from enriched
