def test_post_requires_api_key(client):
    response = client.post("/api/v1/posts", json={"content":"A test post","category":"offers"})
    assert response.status_code == 422
