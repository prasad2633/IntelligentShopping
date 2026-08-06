from sqlalchemy import Column, Integer, String, Float
from backend.database import Base

class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(String)

    event = Column(String)

    target = Column(String)

    value = Column(String)

    timestamp = Column(Float)