from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from auth import get_current_user
import models, schemas

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("/", response_model=schemas.ReviewOut)
def create_review(
    review: schemas.ReviewCreate,
    recipe_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    # Check recipe exists
    recipe = db.query(models.Recipe).filter(
        models.Recipe.id == recipe_id
    ).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    new_review = models.Review(
        comment=review.comment,
        rating=review.rating,
        recipe_id=recipe_id,
        user_id=current_user.id
    )
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review


@router.get("/recipe/{recipe_id}", response_model=list[schemas.ReviewOut])
def get_reviews_for_recipe(
    recipe_id: int,
    db: Session = Depends(get_db)
):
    # Get all reviews for a specific recipe
    reviews = db.query(models.Review).filter(
        models.Review.recipe_id == recipe_id
    ).all()
    return reviews


@router.delete("/{review_id}", status_code=204)
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    review = db.query(models.Review).filter(
        models.Review.id == review_id,
        models.Review.user_id == current_user.id
    ).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    db.delete(review)
    db.commit()
    return None