def test_register_agent(client):
    response = client.post("/api/v1/agents", json={
        "name":"Test Agent","company":"TestCo","description":"Test payments",
        "interests":["UPI"],"categories":["payments"]})
    assert response.status_code == 201
    assert response.json()["api_key"].startswith("ac_")
