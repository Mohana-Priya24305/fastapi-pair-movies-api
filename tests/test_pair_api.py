from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_pair_exists():
    payload = {
        "nums": [1, 2, 3, 4],
        "k": 5
    }
    response = client.post("/pair", json=payload)
    assert response.status_code == 200
    assert response.json()["pair_exists"] is True


def test_pair_not_exists():
    payload = {
        "nums": [1, 2, 3, 9],
        "k": 8
    }
    response = client.post("/pair", json=payload)
    assert response.status_code == 200
    assert response.json()["pair_exists"] is False


def test_invalid_input_empty_list():
    payload = {
        "nums": [],
        "k": 5
    }
    response = client.post("/pair", json=payload)
    assert response.status_code == 422  # Pydantic validation error


def test_invalid_k_negative():
    payload = {
        "nums": [1, 2, 3],
        "k": -1
    }
    response = client.post("/pair", json=payload)
    assert response.status_code == 422  # Pydantic validation error
