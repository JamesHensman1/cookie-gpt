from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class MessageBase(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str


class MessageCreate(MessageBase):
    thread_id: int


class Message(MessageBase):
    id: int
    thread_id: int
    model_used: Optional[str] = None
    timestamp: datetime

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    thread_id: int
    message: str


class ChatResponse(BaseModel):
    message: Message
    assistant_message: Message
