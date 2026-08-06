from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from backend import models
from backend import schemas

from backend.database import engine, SessionLocal

from services.analytics import analyze
from services.recommendation_engine import generate

from services.user_analytics import analyze_user
from services.personalization import recommend

from backend.security import (
    hash_password,
    verify_password
)

import uuid

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# -----------------------------------
# Static Files
# -----------------------------------

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# -----------------------------------
# CORS
# -----------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------------
# Database
# -----------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# -----------------------------------
# Pages
# -----------------------------------

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/login")
def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@app.get("/register")
def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )


# -----------------------------------
# Event Tracking
# -----------------------------------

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

        "message": "saved"

    }


@app.get("/events")
def get_events(
    db: Session = Depends(get_db)
):

    return db.query(models.Event).all()


# -----------------------------------
# Website Analytics
# -----------------------------------

@app.get("/analytics")
def analytics(
    db: Session = Depends(get_db)
):

    events = db.query(models.Event).all()

    stats = analyze(events)

    recommendations = generate(stats)

    return {

        "stats": stats,

        "recommendations": recommendations

    }


# -----------------------------------
# User Analytics
# -----------------------------------

@app.get("/user/{session_id}")
def user_analytics(
    session_id: str,
    db: Session = Depends(get_db)
):

    events = (

        db.query(models.Event)

        .filter(models.Event.session_id == session_id)

        .all()

    )

    if not events:

        return {

            "error": "Session not found"

        }

    profile = analyze_user(events)

    recommendations = recommend(profile)

    return {

        "profile": profile,

        "recommendations": recommendations

    }


# -----------------------------------
# Registered Users
# -----------------------------------

@app.get("/users")
def get_users(
    db: Session = Depends(get_db)
):

    users = db.query(models.User).all()

    return [

        {

            "id": u.id,

            "username": u.username,

            "session_id": u.session_id

        }

        for u in users

    ]


# -----------------------------------
# Register
# -----------------------------------

@app.post("/register")
def register(
    user: schemas.Register,
    db: Session = Depends(get_db)
):

    existing = (

        db.query(models.User)

        .filter(models.User.username == user.username)

        .first()

    )

    if existing:

        return {

            "message": "Username already exists"

        }

    new_user = models.User(

        username=user.username,

        password=hash_password(user.password),

        session_id=str(uuid.uuid4())

    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {

        "message": "Registered Successfully",

        "username": new_user.username,

        "session_id": new_user.session_id

    }


# -----------------------------------
# Login
# -----------------------------------

@app.post("/login")
def login(
    login: schemas.Login,
    db: Session = Depends(get_db)
):

    user = (

        db.query(models.User)

        .filter(models.User.username == login.username)

        .first()

    )

    if not user:

        return {

            "message": "Invalid Username"

        }

    if not verify_password(

        login.password,

        user.password

    ):

        return {

            "message": "Wrong Password"

        }

    return {

        "message": "Login Successful",

        "user_id": user.id,

        "username": user.username,

        "session_id": user.session_id

    }


# -----------------------------------
# Logout
# -----------------------------------

@app.post("/logout")
def logout():

    return {

        "message": "Logged out successfully"

    }