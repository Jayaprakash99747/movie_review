from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, movies, reviews

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Movie Review API",
    description="A comprehensive API for managing movies and reviews",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(reviews.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Movie Review API",
        "docs": "/docs",
        "version": "1.0.0"
    }