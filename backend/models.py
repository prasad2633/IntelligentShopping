from sqlalchemy import Column, Integer, String, Float
from backend.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(String)

    event = Column(String)

    target = Column(String)

    value = Column(String)

    timestamp = Column(Float)

class User(Base):

    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)

    username=Column(String,unique=True,index=True)

    password=Column(String)

    session_id=Column(
        String,
        unique=True,
        default=lambda:str(uuid.uuid4())
    )

    created_at=Column(
        DateTime,
        default=datetime.utcnow
    )
