import pytest
from src.api.api_client import APIClient

@pytest.mark.api
def test_get_users():
    # Using JSONPlaceholder as a public dummy API
    client = APIClient(base_url="https://jsonplaceholder.typicode.com")
    response = client.get("users")
    assert response.status_code == 200
    users = response.json()
    assert len(users) > 0
    assert "name" in users[0]
