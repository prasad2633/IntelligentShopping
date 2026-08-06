from pydantic import BaseModel

class Event(BaseModel):

    session_id: str

    event: str

    target: str

    value: str | None = None

    timestamp: float