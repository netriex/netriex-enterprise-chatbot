from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.chat_service import ChatService
from app.core.dependencies import get_current_user
from app.core.limiter import limiter

router = APIRouter()
# chat_service = ChatService()


class ChatRequest(BaseModel):
    message: str
    session_id: str


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
@limiter.limit("30/minute")
def chat_endpoint(
    request: ChatRequest,
    user=Depends(get_current_user)
):
    client_id = user["client_id"]
    user_id = user["sub"]
    session_id = request.session_id

    chat_service = ChatService(client_id, user_id, session_id)
    reply = chat_service.handle_message(request.message)

    return {"reply": reply}
