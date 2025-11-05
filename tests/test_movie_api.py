from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_movie():
    payload = {
        "title": "Inception",
        "year": 2010,
        "rating": 8.8
    }

    response = client.post("/movies", json=payload)
    assert response.status_code == 201
    data = response.json()
    
    assert data["title"] == "Inception"
    assert data["year"] == 2010
    assert data["rating"] == 8.8
    assert "id" in data  # ID should be returned


def test_get_movie_by_id():
    # First create a movie
    payload = {
        "title": "Interstellar",
        "year": 2014,
        "rating": 8.6
    }

    create_resp = client.post("/movies", json=payload)
    movie_id = create_resp.json()["id"]

    # Now fetch that movie
    response = client.get(f"/movies/{movie_id}")
    
    assert response.status_code == 200
    data = response.json()

    assert data["title"] == "Interstellar"
    assert data["year"] == 2014
    assert data["rating"] == 8.6


def test_list_movies():
    response = client.get("/movies")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1  # Should have at least one movie


def test_create_movie_invalid():
    payload = {
        "title": "Test Movie",
        "year": -2000,   # Invalid year
        "rating": 15     # Invalid rating
    }

    response = client.post("/movies", json=payload)
    assert response.status_code == 422  # Validation failed
