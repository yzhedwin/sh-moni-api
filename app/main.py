from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import chat

app = FastAPI()
# Allow requests from your frontend
origins = [
    "http://localhost:8081",  # Expo dev server
    "http://127.0.0.1:8081",
    # Add your production domain here
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],   # Allow POST, GET, OPTIONS, etc.
    allow_headers=["*"],   # Allow Authorization headers
)

app.include_router(chat.router, prefix="/api/v1/chat", tags=["Chat"])
