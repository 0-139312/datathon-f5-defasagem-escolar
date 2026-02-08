from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_endpoint():
    payload = {
        "dados": {
            "Ano nasc": 2005,
            "IEG": 6.5,
            "IDA": 5.2,
            "IPV": 7.1
        }
    }

    response = client.post("/predict", json=payload)
    assert response.status_code == 200

    body = response.json()
    assert "classe_predita" in body
    assert "probabilidades" in body
    assert isinstance(body["probabilidades"], dict)
