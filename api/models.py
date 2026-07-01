from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime

Base = declarative_base()


class Message(Base):
    __tablename__ = "raw_telegram_messages"

    message_id = Column(Integer, primary_key=True)
    channel = Column(String, primary_key=True)
    text = Column(String)
    date = Column(DateTime)
    views = Column(Integer)