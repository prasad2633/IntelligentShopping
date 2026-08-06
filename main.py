from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from backend import models
from backend import schemas

from backend.database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# -----------------------
# Static Files
# -----------------------

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# -----------------------
# CORS
# -----------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------
# Database
# -----------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# -----------------------
# Home Page
# -----------------------

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# -----------------------
# Save Event
# -----------------------

@app.post("/event")
def save_event(
    event: schemas.Event,
    db: Session = Depends(get_db)
):

    db_event = models.Event(
        session_id=event.session_id,
        event=event.event,
        target=event.target,
        value=str(event.value),
        timestamp=event.timestamp
    )

    db.add(db_event)

    db.commit()

    return {
        "message":"saved"
    }

# -----------------------
# Get Events
# -----------------------

@app.get("/events")
def get_events(
    db: Session = Depends(get_db)
):

    return db.query(models.Event).all()