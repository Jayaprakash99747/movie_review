from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_current_user

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.post("/", response_model=schemas.MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(
    movie: schemas.MovieCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_movie = crud.create_movie(db=db, movie=movie)
    rating_info = crud.get_movie_rating(db, db_movie.id)
    response = schemas.MovieResponse.model_validate(db_movie)
    response.average_rating = rating_info["average_rating"]
    response.review_count = rating_info["review_count"]
    return response

@router.get("/", response_model=List[schemas.MovieResponse])
def list_movies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    movies = crud.get_movies(db, skip=skip, limit=limit)
    results = []
    for movie in movies:
        rating_info = crud.get_movie_rating(db, movie.id)
        movie_response = schemas.MovieResponse.model_validate(movie)
        movie_response.average_rating = rating_info["average_rating"]
        movie_response.review_count = rating_info["review_count"]
        results.append(movie_response)
    return results

@router.get("/search", response_model=List[schemas.MovieResponse])
def search_movies(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    movies = crud.search_movies(db, query=q)
    results = []
    for movie in movies:
        rating_info = crud.get_movie_rating(db, movie.id)
        movie_response = schemas.MovieResponse.model_validate(movie)
        movie_response.average_rating = rating_info["average_rating"]
        movie_response.review_count = rating_info["review_count"]
        results.append(movie_response)
    return results

@router.get("/{movie_id}", response_model=schemas.MovieWithReviews)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    db_movie = crud.get_movie(db, movie_id=movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    reviews = crud.get_movie_reviews(db, movie_id)
    rating_info = crud.get_movie_rating(db, movie_id)
    
    movie_response = schemas.MovieWithReviews.model_validate(db_movie)
    movie_response.average_rating = rating_info["average_rating"]
    movie_response.review_count = rating_info["review_count"]
    movie_response.reviews = [
        schemas.ReviewResponse(
            **review.__dict__,
            username=review.user.username
        ) for review in reviews
    ]
    return movie_response

@router.put("/{movie_id}", response_model=schemas.MovieResponse)
def update_movie(
    movie_id: int,
    movie: schemas.MovieUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_movie = crud.update_movie(db, movie_id=movie_id, movie_update=movie)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    rating_info = crud.get_movie_rating(db, movie_id)
    response = schemas.MovieResponse.model_validate(db_movie)
    response.average_rating = rating_info["average_rating"]
    response.review_count = rating_info["review_count"]
    return response

@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    success = crud.delete_movie(db, movie_id=movie_id)
    if not success:
        raise HTTPException(status_code=404, detail="Movie not found")
    return None