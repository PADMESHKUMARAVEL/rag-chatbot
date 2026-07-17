from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.api.upload import router as upload_router
from app.api.quiz import router as quiz_router

app = FastAPI(
    title="AI Learning Assistant",
    version="0.1.0"
)

app.include_router(chat_router)
app.include_router(upload_router)
app.include_router(quiz_router)


@app.get("/")
def home():
    return {
        "message": "AI Learning Assistant API Running"
    }