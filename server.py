from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from arin.graph import chat, make_arin
from arin.orders import connect

app = FastAPI(title="Talk to Arin")
db = connect("arin.db")
visitors = {}


class Start(BaseModel):
    episode: int = Field(ge=0, le=100)


class Message(BaseModel):
    visitor: str
    text: str = Field(min_length=1, max_length=500)


@app.post("/start")
def start(body: Start):
    """Begin a chat. Returns a secret visitor code."""
    visitor = str(uuid4())
    visitors[visitor] = make_arin(db, visitor, body.episode)
    return {"visitor": visitor}


@app.post("/chat")
def talk(body: Message):
    """Send Arin one message and get his reply."""
    if body.visitor not in visitors:
        raise HTTPException(404, "Start a chat first")
    config = {"configurable": {"thread_id": body.visitor}}
    return {"reply": chat(visitors[body.visitor], config, body.text)}