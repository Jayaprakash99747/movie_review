from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    genre: Optional[str] = None
    release_year: Optional[int] = Field(None, ge=1800, le=2100)
    director: Optional[str] = None

class MovieCreate(MovieBase):
    pass

class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    genre: Optional[str] = None
    release_year: Optional[int] = Field(None, ge=1800, le=2100)
    director: Optional[str] = None

class MovieResponse(MovieBase):
    id: int
    created_at: datetime
    average_rating: Optional[float] = None
    review_count: int = 0
    
    class Config:
        from_attributes = True

class ReviewBase(BaseModel):
    rating: float = Field(..., ge=0.0, le=10.0)
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    movie_id: int

class ReviewResponse(ReviewBase):
    id: int
    movie_id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
        exclude = {"user"} 
        
class MovieWithReviews(MovieResponse):
    reviews: List[ReviewResponse] = []
    
    class Config:
        from_attributes = True
        