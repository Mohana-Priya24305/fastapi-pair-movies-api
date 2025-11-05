from typing import List, Dict

movies: List[Dict] = []
movie_id_counter = 1


def create_movie(movie_data: Dict) -> Dict:
    """
    Saves a movie and returns the stored object with ID.
    movie_data format: {"title":..., "year":..., "rating":...}
    """
    global movie_id_counter

    movie = movie_data.copy()
    movie["id"] = movie_id_counter

    movies.append(movie)
    movie_id_counter += 1

    return movie


def get_movie(movie_id: int) -> Dict:
    """
    Returns movie by ID or None if not found
    """
    for m in movies:
        if m["id"] == movie_id:
            return m
    return None


def list_movies() -> List[Dict]:
    """
    Returns all movies
    """
    return movies


def reset_movies():
    """
    Helper for tests — resets movie data
    """
    global movies, movie_id_counter
    movies = []
    movie_id_counter = 1
