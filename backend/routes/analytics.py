from fastapi import APIRouter

router = APIRouter()

events=[]

@router.post("/event")

def save(event:dict):

    events.append(event)

    return {"saved":True}