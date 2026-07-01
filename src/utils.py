import json
from pathlib import Path
from datetime import datetime


def create_directories():
    """
    Create all required project directories.
    """

    base_dir = Path(__file__).resolve().parent.parent

    directories = [
        base_dir / "data" / "raw" / "telegram_messages",
        base_dir / "data" / "raw" / "images",
        base_dir / "logs"
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


def get_today_folder():
    """
    Returns today's data folder.
    """

    base_dir = Path(__file__).resolve().parent.parent

    today = datetime.now().strftime("%Y-%m-%d")

    folder = (
        base_dir
        / "data"
        / "raw"
        / "telegram_messages"
        / today
    )

    folder.mkdir(parents=True, exist_ok=True)

    return folder


def save_json(data, channel_name):
    """
    Save scraped messages as JSON.
    """

    output_folder = get_today_folder()

    filename = output_folder / f"{channel_name}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


def get_image_folder(channel_name):
    """
    Returns image folder for a Telegram channel.
    """

    base_dir = Path(__file__).resolve().parent.parent

    folder = (
        base_dir
        / "data"
        / "raw"
        / "images"
        / channel_name
    )

    folder.mkdir(parents=True, exist_ok=True)

    return folder