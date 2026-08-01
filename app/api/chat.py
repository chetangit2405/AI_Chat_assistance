from fastapi import APIRouter

from app.models.chat_models import (
    ChatRequest,
    ChatResponse,
)

from app.services.llm_service import LLMService

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    answer = LLMService.get_response(request.message)

    return ChatResponse(
        response=answer
    )