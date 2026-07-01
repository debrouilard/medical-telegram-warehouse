{{ config(materialized='table') }}

SELECT

    s.message_id,

    c.channel_key,

    d.date_key,

    s.message_text,

    s.message_length,

    s.views,

    s.forwards,

    s.has_image

FROM {{ ref('stg_telegram_messages') }} s

JOIN {{ ref('dim_channels') }} c

ON s.channel_name = c.channel_name

JOIN {{ ref('dim_dates') }} d

ON CAST(s.message_date AS DATE)=d.full_date