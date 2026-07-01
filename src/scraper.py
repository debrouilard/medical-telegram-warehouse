import os
from dotenv import load_dotenv

from telethon import TelegramClient
from telethon.errors import FloodWaitError

from logger import setup_logger
from utils import (
    create_directories,
    save_json,
    get_image_folder
)

load_dotenv()

logger = setup_logger()

create_directories()