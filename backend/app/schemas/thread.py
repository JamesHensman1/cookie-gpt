from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class ThreadBase(BaseModel):
    title: str
    pinned: bool = False
    archived: bool = False
    tags: List[str] = []


class ThreadCreate(ThreadBase):
    pass


class ThreadUpdate(BaseModel):
    title: Optional[str] = None
    pinned: Optional[bool] = None
    archived: Optional[bool] = None
    tags: Optional[List[str]] = None


class Thread(ThreadBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
