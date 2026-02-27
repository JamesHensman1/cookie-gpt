from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.thread import Thread
from app.schemas.thread import Thread as ThreadSchema, ThreadCreate, ThreadUpdate

router = APIRouter()


@router.post("/", response_model=ThreadSchema, status_code=201)
async def create_thread(
    thread_data: ThreadCreate,
    db: Session = Depends(get_db)
):
    """Create a new thread"""
    # TODO: Get user_id from JWT token
    user_id = 1  # Placeholder

    new_thread = Thread(
        user_id=user_id,
        title=thread_data.title,
        pinned=thread_data.pinned,
        archived=thread_data.archived,
        tags=thread_data.tags
    )
    db.add(new_thread)
    db.commit()
    db.refresh(new_thread)

    return new_thread


@router.get("/", response_model=List[ThreadSchema])
async def get_threads(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all threads for current user"""
    # TODO: Get user_id from JWT token
    user_id = 1  # Placeholder

    threads = db.query(Thread).filter(
        Thread.user_id == user_id
    ).offset(skip).limit(limit).all()

    return threads


@router.get("/{thread_id}", response_model=ThreadSchema)
async def get_thread(thread_id: int, db: Session = Depends(get_db)):
    """Get a specific thread"""
    thread = db.query(Thread).filter(Thread.id == thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    return thread


@router.patch("/{thread_id}", response_model=ThreadSchema)
async def update_thread(
    thread_id: int,
    thread_data: ThreadUpdate,
    db: Session = Depends(get_db)
):
    """Update a thread"""
    thread = db.query(Thread).filter(Thread.id == thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    # Update fields
    update_data = thread_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(thread, field, value)

    db.commit()
    db.refresh(thread)

    return thread


@router.delete("/{thread_id}", status_code=204)
async def delete_thread(thread_id: int, db: Session = Depends(get_db)):
    """Delete a thread"""
    thread = db.query(Thread).filter(Thread.id == thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    db.delete(thread)
    db.commit()

    return None
