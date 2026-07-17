from fastapi import FastAPI

from app.api import upload
from app.api import chat
from app.api import quiz
from app.api import upload

from fastapi import APIRouter
from pydantic import BaseModel
from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.api.upload import router as upload_router

from app.services.qa import answer_question
router = APIRouter()

app = FastAPI(
    title="AI Learning Assistant"
)
app.include_router(
    upload.router,
    prefix="/upload",
    tags=["Upload"]
)
app.include_router(
    upload.router,
    prefix="/upload",
    tags=["Upload"]
)

app.include_router(
    chat.router,
    prefix="/chat",
    tags=["Chat"]
)

app.include_router(
    quiz.router,
    prefix="/quiz",
    tags=["Quiz"]
)

app.include_router(chat_router)
app.include_router(upload_router)

@app.get("/")
def home():
    return {"message": "Running"}

class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask(request: QuestionRequest):
    answer = answer_question(request.question)

    return {
        "question": request.question,
        "answer": answer
    }