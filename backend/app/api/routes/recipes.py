from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.recipe import Recipe
from app.schemas.recipe import Recipe as RecipeSchema, RecipeCreate, RecipeUpdate

router = APIRouter()


@router.post("/", response_model=RecipeSchema, status_code=201)
async def create_recipe(
    recipe_data: RecipeCreate,
    db: Session = Depends(get_db)
):
    """Create a new recipe"""
    # TODO: Get user_id from JWT token
    user_id = 1  # Placeholder

    new_recipe = Recipe(
        user_id=user_id,
        title=recipe_data.title,
        content=recipe_data.content,
        difficulty=recipe_data.difficulty,
        dietary_tags=recipe_data.dietary_tags,
        is_keeper=recipe_data.is_keeper
    )
    db.add(new_recipe)
    db.commit()
    db.refresh(new_recipe)

    return new_recipe


@router.get("/", response_model=List[RecipeSchema])
async def get_recipes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all recipes for current user"""
    # TODO: Get user_id from JWT token
    user_id = 1  # Placeholder

    recipes = db.query(Recipe).filter(
        Recipe.user_id == user_id
    ).offset(skip).limit(limit).all()

    return recipes


@router.get("/{recipe_id}", response_model=RecipeSchema)
async def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Get a specific recipe"""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    return recipe


@router.patch("/{recipe_id}", response_model=RecipeSchema)
async def update_recipe(
    recipe_id: int,
    recipe_data: RecipeUpdate,
    db: Session = Depends(get_db)
):
    """Update a recipe"""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Update fields
    update_data = recipe_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(recipe, field, value)

    db.commit()
    db.refresh(recipe)

    return recipe


@router.delete("/{recipe_id}", status_code=204)
async def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Delete a recipe"""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    db.delete(recipe)
    db.commit()

    return None
