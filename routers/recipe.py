from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import models, schemas
from auth import get_current_user

router = APIRouter()

@router.post("/recipes/", response_model=schemas.RecipeOut)
def create_recipe(recipe: schemas.RecipeCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    new_recipe = models.Recipe(
        title=recipe.title,
        description=recipe.description,
        ingredients=recipe.ingredients,
        instructions=recipe.instructions,
        owner_id=current_user.id
    )
    db.add(new_recipe)
    db.commit()
    db.refresh(new_recipe)
    return new_recipe

@router.get("/recipes/", response_model=List[schemas.RecipeOut])
def get_recipe(db: Session = Depends(get_db)):
    recipes = db.query(models.Recipe).all()


    @router.get("/recipes/{recipe_id}", response_model=schemas.RecipeOut)
    def get_recipe_by_id(recipe_id: int, db: Session = Depends(get_db)):
        recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
        if not recipe:
            raise HTTPException(status_code=404, detail="Recipe not found")
        return recipe
    
    @router.put("/recipes/{recipe_id}", response_model=schemas.RecipeOut)
    def update_recipe(recipe_id: int, recipe_update: schemas.RecipeCreate, db: Session
                      = Depends(get_db), current_user: models.User = Depends(get_current_user)):
        recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
        if not recipe:
            raise HTTPException(status_code=404, detail="Recipe not found")
        if recipe.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized to update this recipe")
        
        for field, value in recipe_update.dict(exclude_unset=True).items():
            setattr(recipe, field, value)

            db.commit()
            db.refresh(recipe)
        return recipe
    
    @router.delete("/recipes/{recipe_id}")
    def delete_recipe(recipe_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
        recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
        if not recipe:
            raise HTTPException(status_code=404, detail="Recipe not found")
        if recipe.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized to delete this recipe")
        
        db.delete(recipe)
        db.commit()
        return {"detail": "Recipe deleted successfully"}