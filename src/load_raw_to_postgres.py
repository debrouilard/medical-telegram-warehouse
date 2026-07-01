import os
import json
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

load_dotenv()

# -----------------------
# PostgreSQL Connection
# -----------------------

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = conn.cursor()

# -----------------------
# Create Schema
# -----------------------

cursor.execute("""
CREATE SCHEMA IF NOT EXISTS raw;
""")

# -----------------------
# Create Table
# -----------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS raw.telegram_messages(

    message_id BIGINT,

    channel_name TEXT,

    message_date TIMESTAMP,

    message_text TEXT,

    views INTEGER,

    forwards INTEGER,

    has_media BOOLEAN,

    image_path TEXT

);
""")

conn.commit()

# -----------------------
# Read JSON Files
# -----------------------

base_dir = Path(__file__).resolve().parent.parent

json_folder = (
    base_dir /
    "data" /
    "raw" /
    "telegram_messages"
)

json_files = list(json_folder.rglob("*.json"))

print(f"Found {len(json_files)} JSON files.")

# -----------------------
# Load Data
# -----------------------

for file in json_files:

    with open(file, encoding="utf-8") as f:

        messages = json.load(f)

    for message in messages:

        cursor.execute("""

        INSERT INTO raw.telegram_messages(

            message_id,
            channel_name,
            message_date,
            message_text,
            views,
            forwards,
            has_media,
            image_path

        )

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

        """,

        (

            message["message_id"],
            message["channel_name"],
            message["message_date"],
            message["message_text"],
            message["views"],
            message["forwards"],
            message["has_media"],
            message["image_path"]

        )

        )

conn.commit()

cursor.close()

conn.close()

print("Raw data loaded successfully.")