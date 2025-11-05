from os import environ

# API key for TMDB (must be set in environment)
MOVIE_API_KEY = environ.get("MOVIE_API_KEY")

# Base URL for movie API (default: TMDB v3)
MOVIE_API_BASE_URL = environ.get("MOVIE_API_BASE_URL", "https://api.themoviedb.org/3")

# Ensure required env variables exist
if not MOVIE_API_KEY:
    raise RuntimeError("Missing required environment variable: MOVIE_API_KEY")

# HTTP settings
HTTP_TIMEOUT = 5.0  # seconds
HTTP_RETRIES = 1     # number of retry attempts
