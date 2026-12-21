from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_quantum_random():
    response = client.get("/quantum-random/4")
    assert response.status_code == 200
    data = response.json()
    assert data["qubits_used"] == 4
    assert 0 <= data["random_integer"] <= 15

def test_quantum_entangle():
    response = client.get("/quantum-entangle/100")
    assert response.status_code == 200
    counts = response.json()["measurement_counts"]
    assert set(counts.keys()).issubset({"00", "11"})
