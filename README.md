# Movie Review Backend (FastAPI)

## Tech stack
- FastAPI
- Python 3.10+
- SQLAlchemy
- PostgreSQL
- Alembic (recommended for migrations)
- Uvicorn

## Setup (local)
1. Clone
2. Create virtualenv:
   python -m venv .venv
   activate virtualenv
   source .venv/bin/activate

   cd movie_review_backend

3. Install:
   pip install -r requirements.txt
4. Create a Postgres DB and set 

* Create .env file (optional) for      settings to store the database credentials and so etc...:

# .env:
# Database for postgresql
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=yourdb_password
DB_NAME=movie_db
# JWT / Auth
# python3 -c "import secrets; 
# print(secrets.token_hex(32))"

SECRET_KEY=9a99f004335937d0c0d183ef1114be7ad9a43f4695c34d8f2959f3b21b7c0f96
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
------------------------------------
DATABASE_URL:
   export DATABASE_URL=postgresql://user:pass@localhost:5432/movie_db

5. Run migrations (recommended):
   alembic init alembic
   configure alembic.ini to use DATABASE_URL and models metadata
   alembic revision --autogenerate -m "init"
   alembic upgrade head
6. Run:
   uvicorn app.main:app --reload --port 8000
   you can see all endpoints in the http://127.0.0.1:8000/docs/ 

------------------------------------
# Movie Review Backend API
# Overview

This project is a Movie Review System backend built using FastAPI and PostgreSQL.
It enables users to:

Register and login (JWT authentication)

Add movies

Post reviews

View movies and reviews

Search movies

Compute movie ratings

The backend is production-ready, modular, and follows best practices for maintainability and scalability.

Architecture
1. Layered Architecture

The project follows a layered architecture:

Client (Postman / Frontend)
        |
        v
FastAPI Routes / Controllers
        |
        v
Services / Business Logic (optional for complex projects)
        |
        v
SQLAlchemy ORM Models
        |
        v
PostgreSQL Database


Explanation of layers:

Routes / Controllers

app/routes/ contains the FastAPI endpoints.

Routes handle HTTP requests, validate input via Pydantic schemas, and call database operations.

Models

app/models/ contains SQLAlchemy models (User, Movie, Review).

Defines database tables and relationships.

Schemas (Pydantic)

app/schemas/ defines request and response models.

Ensures data validation and serialization.

Utilities & Dependencies

app/utils/ contains password hashing, token verification, and dependency functions.

app/core/security.py handles JWT creation.

Database Layer

app/core/database.py sets up SQLAlchemy engine and session.

PostgreSQL is used as the relational database.

Authentication

JWT-based authentication using python-jose.

OAuth2PasswordBearer handles token validation.

Dockerized Deployment

Docker containerizes the backend.

docker-compose spins up both PostgreSQL and backend services.

2. ER Diagram
+---------+        1        +----------+        1..*        +-----------+
|  User   | --------------> |  Movie   | <------------------ |  Review   |
+---------+                 +----------+                    +-----------+
| id PK   |                 | id PK    |                    | id PK     |
| email   |                 | title    |                    | rating    |
| name    |                 | genre    |                    | comment   |
| hashed  |                 | owner_id |                    | user_id FK|
+---------+                 | year     |                    | movie_id FK
                           +----------+                    +-----------+

How to Run the Project
Prerequisites

Docker & Docker-compose installed

Python 3.10+ (optional if running without Docker)

Steps

Clone the repository

git clone <repo_url>
cd movie_review_backend


Environment Variables

Create a .env file in the root:

DATABASE_URL=postgresql://postgres:postgres@db:5432/moviedb
JWT_SECRET=super-secret
ACCESS_TOKEN_EXPIRE_MINUTES=60


Build and run using Docker

docker-compose up --build


PostgreSQL will be available on port 5432

FastAPI backend will be available on port 8000

Access API Documentation

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

Running without Docker (Optional)

Create a Python virtual environment:

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows


Install dependencies:

pip install -r requirements.txt


Make sure PostgreSQL is running and update DATABASE_URL in .env.

Run the server:

uvicorn app.main:app --reload


Server will run at: http://localhost:8000

Example Usage
Register User
POST /auth/register
{
  "email": "user@example.com",
  "name": "Alice",
  "password": "12345"
}

Login
POST /auth/login?email=user@example.com&password=12345


Response:

{ "access_token": "JWT_TOKEN" }

Add Movie
POST /movies
Authorization: Bearer JWT_TOKEN
{
  "title": "Inception",
  "description": "A mind-bending thriller",
  "genre": "Sci-Fi",
  "release_year": 2010
}

Add Review
POST /reviews/{movie_id}
Authorization: Bearer JWT_TOKEN
{
  "rating": 5,
  "comment": "Amazing movie!"
}

Notes

Users can only post one review per movie

Average ratings are computed dynamically from reviews

JWT tokens expire in 60 minutes