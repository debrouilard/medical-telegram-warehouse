from dagster import job, op, schedule
import asyncio

from src.scraper import run_scraper
from src.load_raw_to_postgres import PostgresLoader
from src.yolo_detect import process_image_folder


# =========================
# CONFIG
# =========================
API_ID = "your_api_id"
API_HASH = "your_api_hash"
CHANNELS = ["channel1", "channel2"]

DB_URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/volunteer_db"


# =========================
# OP 1 — SCRAPE
# =========================
@op
def scrape_telegram_data():
    data = asyncio.run(run_scraper(CHANNELS, API_ID, API_HASH))
    return data


# =========================
# OP 2 — LOAD RAW
# =========================
@op
def load_raw_to_postgres(data):
    loader = PostgresLoader(DB_URL)
    loader.load(data)
    return "loaded"


# =========================
# OP 3 — RUN DBT
# =========================
@op
def run_dbt_transformations():
    import os
    os.system("cd medical_warehouse && dbt run")
    return "dbt complete"


# =========================
# OP 4 — YOLO ENRICHMENT
# =========================
@op
def run_yolo_enrichment():
    input_folder = "data/images"
    output_csv = "data/processed/detections.csv"

    process_image_folder(input_folder, output_csv)
    return "yolo complete"


# =========================
# JOB PIPELINE
# =========================
@job
def analytics_pipeline():
    data = scrape_telegram_data()
    loaded = load_raw_to_postgres(data)
    dbt = run_dbt_transformations()
    yolo = run_yolo_enrichment()

    return yolo


# =========================
# DAILY SCHEDULE
# =========================
@schedule(
    job=analytics_pipeline,
    cron_schedule="0 6 * * *",  # every day at 6 AM
    execution_timezone="Africa/Addis_Ababa",
)
def daily_schedule(_context):
    return {}