# tests/test_auth.py
def test_register(client):
    response = client.post('/api/auth/register', json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "Test@123"
    })
    assert response.status_code == 201
    assert "token" in response.json