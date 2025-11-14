from fastapi.testclient import TestClient

def test_create_strategy(client: TestClient):
    response = client.post(
        "/api/v1/strategies/",
        json={
            "name": "My First Strategy",
            "description": "A simple strategy",
            "broker": "upbit",
            "market": "KRW-BTC",
            "rules": {},
        },
    )
    assert response.status_code == 200
    content = response.json()
    assert content["name"] == "My First Strategy"
    assert "id" in content
