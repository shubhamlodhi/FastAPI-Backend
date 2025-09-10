from fastapi import APIRouter
from app.models.chat import ChatRequest
from app.services.chat_service import get_chat_response

router = APIRouter()

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
    reply = await get_chat_response(request.message)
    return {"reply": reply}

