from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class MessageSchema(BaseModel):
    message_id: int
    channel: str
    text: Optional[str]
    date: datetime
    views: Optional[int]

    class Config:
        orm_mode = True


class TopProductSchema(BaseModel):
    label: str
    total_mentions: int


class ChannelActivitySchema(BaseModel):
    channel: str
    total_messages: int