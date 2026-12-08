from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert "Hello GCP CI/CD" in response.data.decode("utf-8")