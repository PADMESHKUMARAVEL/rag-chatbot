from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.qa import answer_question

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/ask", response_model=ChatResponse)
def ask(request: ChatRequest):
    answer = answer_question(request.question)
    return ChatResponse(answer=answer)