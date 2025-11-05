
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI(title="Movie & Pair API", description="API for managing movies and finding pairs.")

@app.get("/", summary="API Root", tags=["Info"])
def root():
    return {"message": "Welcome to the Movie & Pair API! Visit /docs for interactive documentation."}

class MovieCreate(BaseModel):
    title: str = Field(..., description="Movie title")
    year: int = Field(..., ge=1888, description="Year of release (>=1888)")
    rating: float = Field(..., ge=0, le=10, description="Rating (0-10)")

class Movie(MovieCreate):
    id: int = Field(..., description="Movie ID")

movies: List[Movie] = []
movie_id_counter = 1

@app.post("/movies", response_model=Movie, status_code=201, summary="Create Movie")
def create_movie(movie: MovieCreate):
    global movie_id_counter
    movie_obj = Movie(id=movie_id_counter, **movie.dict())
    movies.append(movie_obj)
    movie_id_counter += 1
    return movie_obj

@app.get("/movies/{movie_id}", response_model=Optional[Movie], summary="Get Movie")
def get_movie(movie_id: int):
    for m in movies:
        if m.id == movie_id:
            return m
    return None

@app.get("/movies", response_model=List[Movie], summary="List Movies")
def list_movies():
    return movies

# Include additional routers (pair logic, etc.)
from app.routers import pair as pair_router
app.include_router(pair_router.router)


# Include additional routers (pair logic, etc.)
from app.routers import pair as pair_router

app.include_router(pair_router.router)
