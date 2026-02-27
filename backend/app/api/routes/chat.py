from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.message import ChatRequest, ChatResponse, Message as MessageSchema
from app.services.openai_service import OpenAIService
from app.models.message import Message
from app.models.thread import Thread

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def send_message(
    chat_request: ChatRequest,
    db: Session = Depends(get_db)
):
    """Send a message and get AI response"""
    # Verify thread exists
    thread = db.query(Thread).filter(Thread.id == chat_request.thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    # Save user message
    user_message = Message(
        thread_id=chat_request.thread_id,
        role="user",
        content=chat_request.message
    )
    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    # Get conversation history
    messages = db.query(Message).filter(
        Message.thread_id == chat_request.thread_id
    ).order_by(Message.timestamp).all()

    # Get AI response
    openai_service = OpenAIService()
    ai_response = await openai_service.get_chat_completion(messages)

    # Save assistant message
    assistant_message = Message(
        thread_id=chat_request.thread_id,
        role="assistant",
        content=ai_response["content"],
        model_used=ai_response["model"]
    )
    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    return {
        "message": user_message,
        "assistant_message": assistant_message
    }
