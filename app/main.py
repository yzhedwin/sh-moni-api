from fastapi import FastAPI
from routes import chat

app = FastAPI()

app.include_router(chat.router, prefix="/api/v1/chat", tags=["Chat"])
