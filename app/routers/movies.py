from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.movie_service import search_movies

router = APIRouter()

@router.get("/api/movies")
async def movies(q: Optional[str] = Query(None), page: int = Query(1, ge=1)):
    """
    Search movies by title.
    If q is empty, return empty results.
    Handles upstream movie API errors with 502.
    """
    
    # Case 1: no query string -> return empty results
    if not q:
        return {"page": page, "total_pages": 0, "total_results": 0, "results": []}

    try:
        # call service
        data = await search_movies(q, page=page)
        return data
    
    except Exception:
        # Upstream failure
        raise HTTPException(status_code=502, detail="Upstream movie service error")
