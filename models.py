# models.py
from sqlalchemy import Column, String, DateTime
from database import Base

class Event(Base):
    __tablename__ = "events"

    site_id = Column(String, primary_key=True)
    event_type = Column(String)
    path = Column(String)
    user_id = Column(String)
    timestamp = Column(DateTime)
