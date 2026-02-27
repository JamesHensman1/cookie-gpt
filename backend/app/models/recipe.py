from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    current_version = Column(String, default="1.0")
    content = Column(Text, nullable=False)
    difficulty = Column(String)  # 'easy', 'medium', 'hard'
    dietary_tags = Column(JSON, default=list)  # ['vegan', 'gluten-free', etc.]
    is_keeper = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="recipes")
    versions = relationship("RecipeVersion", back_populates="recipe", cascade="all, delete-orphan")


class RecipeVersion(Base):
    __tablename__ = "recipe_versions"

    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    version_number = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    changes = Column(Text)  # Description of what changed
    notes = Column(Text)  # Additional notes
    rating = Column(Float)  # Optional rating (1-10)
    timestamp = Column(DateTime, default=datetime.utcnow)

    # Relationships
    recipe = relationship("Recipe", back_populates="versions")
