from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/", response_model=schemas.ReviewResponse, status_code=status.HTTP_201_CREATED)
def create_review(
    review: schemas.ReviewCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    movie = crud.get_movie(db, movie_id=review.movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    db_review = crud.create_review(db=db, review=review, user_id=current_user.id)
    response = schemas.ReviewResponse.model_validate(db_review)
    # response.username = current_user.username
    return response

@router.get("/{movie_id}", response_model=List[schemas.ReviewResponse])
def get_movie_reviews(movie_id: int, db: Session = Depends(get_db)):
    movie = crud.get_movie(db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    reviews = crud.get_movie_reviews(db, movie_id=movie_id)
    return [
        schemas.ReviewResponse(
            **review.__dict__,
            username=review.user.username
        ) for review in reviews
    ]