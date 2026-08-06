from pydantic import BaseModel

class Event(BaseModel):

    session_id: str

    event: str

    target: str

    value: str | None = None

    timestamp: float

class Register(BaseModel):

    username: str

    password: str


class Login(BaseModel):

    username: str

    password: str