from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models, schemas
from .utils import get_password_hash
from typing import Optional, List

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_movie(db: Session, movie: schemas.MovieCreate):
    db_movie = models.Movie(**movie.model_dump())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

def get_movie(db: Session, movie_id: int):
    return db.query(models.Movie).filter(models.Movie.id == movie_id).first()

def get_movies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Movie).offset(skip).limit(limit).all()

def search_movies(db: Session, query: str):
    search = f"%{query}%"
    return db.query(models.Movie).filter(
        (models.Movie.title.ilike(search)) |
        (models.Movie.genre.ilike(search)) |
        (models.Movie.director.ilike(search))
    ).all()

def update_movie(db: Session, movie_id: int, movie_update: schemas.MovieUpdate):
    db_movie = get_movie(db, movie_id)
    if db_movie:
        update_data = movie_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_movie, key, value)
        db.commit()
        db.refresh(db_movie)
    return db_movie

def delete_movie(db: Session, movie_id: int):
    movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()

    if not movie:
        return False

    # Delete related reviews manually (ORM cascade)
    db.query(models.Review).filter(models.Review.movie_id == movie_id).delete()

    db.delete(movie)
    db.commit()
    return True


def create_review(db: Session, review: schemas.ReviewCreate, user_id: int):
    db_review = models.Review(
        **review.model_dump(),
        user_id=user_id
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_movie_reviews(db: Session, movie_id: int):
    return db.query(models.Review).filter(models.Review.movie_id == movie_id).all()

def get_movie_rating(db: Session, movie_id: int):
    result = db.query(
        func.avg(models.Review.rating).label('average'),
        func.count(models.Review.id).label('count')
    ).filter(models.Review.movie_id == movie_id).first()
    
    return {
        "average_rating": round(result.average, 2) if result.average else None,
        "review_count": result.count
    }