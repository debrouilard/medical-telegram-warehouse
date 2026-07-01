{{ config(materialized='view') }}

SELECT

    message_id,

    channel_name,

    CAST(message_date AS TIMESTAMP) AS message_date,

    TRIM(message_text) AS message_text,

    LENGTH(message_text) AS message_length,

    COALESCE(views,0) AS views,

    COALESCE(forwards,0) AS forwards,

    has_media,

    image_path,

    CASE

        WHEN image_path IS NULL THEN FALSE

        ELSE TRUE

    END AS has_image

FROM raw.telegram_messages

WHERE message_text IS NOT NULL