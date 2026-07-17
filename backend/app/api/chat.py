from fastapi import APIRouter
from pydantic import BaseModel
from app.services.qa import answer_question

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

class QuestionRequest(BaseModel):
    question: str

@router.post("/ask")
def ask(request: QuestionRequest):
    return {
        "answer": answer_question(request.question)
    }
