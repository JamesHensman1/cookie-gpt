from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class RecipeBase(BaseModel):
    title: str
    content: str
    difficulty: Optional[str] = None
    dietary_tags: List[str] = []
    is_keeper: bool = False


class RecipeCreate(RecipeBase):
    pass


class RecipeUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    difficulty: Optional[str] = None
    dietary_tags: Optional[List[str]] = None
    is_keeper: Optional[bool] = None


class RecipeVersion(BaseModel):
    id: int
    recipe_id: int
    version_number: str
    content: str
    changes: Optional[str] = None
    notes: Optional[str] = None
    rating: Optional[float] = None
    timestamp: datetime

    class Config:
        from_attributes = True


class Recipe(RecipeBase):
    id: int
    user_id: int
    current_version: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
