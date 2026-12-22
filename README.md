# Containerized Hybrid Quantum-Classical Microservice

[![Quantum Microservice CI/CD](https://github.com)](https://github.com)
[![Live API](https://shields.io)](https://quantum-cloud-microservice.onrender.com/docs)
[![Python](https://shields.io)](https://python.org)
[![Docker](https://shields.io)](https://docker.com)

## 📌 Overview
Traditional web and mobile applications cannot execute quantum circuits directly because quantum hardware operates in specialized cloud environments. This project implements a **cloud-native hybrid quantum-classical backend microservice** using **Python, FastAPI, IBM Qiskit, and Docker**.

It exposes quantum simulation capabilities over standard **REST APIs**, enabling classical applications to request true quantum-simulated random numbers and Bell State entanglement distributions on demand—backed by automated **Pytest** verification, **GitHub Actions CI/CD**, and live cloud deployment on **Render**.

---

## 🚀 Live Public Endpoints
* **Interactive Swagger UI:** [https://quantum-cloud-microservice.onrender.com/docs](https://quantum-cloud-microservice.onrender.com/docs)
* **Health Check:** [https://quantum-cloud-microservice.onrender.com/health](https://quantum-cloud-microservice.onrender.com/health)
* **Quantum Entanglement (500 shots):** [https://quantum-cloud-microservice.onrender.com/quantum-entangle/500](https://quantum-cloud-microservice.onrender.com/quantum-entangle/500)
* **Quantum Random Number Generator (8 qubits):** [https://quantum-cloud-microservice.onrender.com/quantum-random/8](https://quantum-cloud-microservice.onrender.com/quantum-random/8)

*(Note: Hosted on Render's free tier—initial requests after 15 minutes of inactivity may take ~30–50 seconds for container cold start).*

---

## 🏗️ System & CI/CD Architecture
<img width="1344" height="756" alt="architecture png" src="https://github.com/user-attachments/assets/99e8e8c8-67f5-44c0-be64-2d96782ea3e9" />

```text

```

---

## ⚛️ API Endpoints & Real-World Use Cases

| Method | Endpoint | Input Limits | Quantum Concept | Real-World Use Case |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/health` | None | Service Health | Load balancer & container readiness monitoring |
| `GET` | `/quantum-random/{num_bits}` | `1` to `16` qubits | **Superposition** (`H` gates) | Generating unpredictable cryptographic keys & session tokens |
| `GET` | `/quantum-entangle/{shots}` | `10` to `10,000` shots | **Bell State Entanglement** (`H` + `CNOT`) | Verifying quantum channel integrity (`00` / `11` states) & circuit benchmarking |

---

## 📊 Sample API Output

### `GET /quantum-entangle/500`
```json
{
  "algorithm": "Bell State Quantum Entanglement",
  "total_shots": 500,
  "measurement_counts": {
    "11": 258,
    "00": 242
  },
  "circuit_diagram": "     ┌───┐     ┌─┐   \nq_0: ┤ H ├──■──┤M├───\n     └───┘┌─┴─┐└╥┘┌─┐\nq_1: ─────┤ X ├─╫─┤M├\n          └───┘ ║ └╥┘\nc: 2/═══════════╩══╩═\n                0  1 "
}
```

### `GET /quantum-random/8`
```json
{
  "algorithm": "Quantum Random Number Generator (Superposition)",
  "qubits_used": 8,
  "binary_result": "10110101",
  "random_integer": 181
}
```

---

## 📁 Repository Structure

```text
Quantum-cloud-microservice/
├── .github/
│   └── workflows/
│       └── ci-cd.yml       # Automated Pytest & Docker build pipeline on push/PR
├── tests/
│   └── test_app.py         # Automated unit tests for endpoints and input validation
├── app.py                  # FastAPI application and IBM Qiskit circuit logic
├── Dockerfile              # Lightweight python:3.11-slim container definition
├── requirements.txt        # FastAPI, Uvicorn, Qiskit, Qiskit-Aer, Pytest, HTTPX
└── README.md               # Architecture and API documentation
```

---

## 🛠️ Local Setup & Docker Execution

### Run with Docker
```bash
# Clone the repository
git clone https://github.com
cd Quantum-cloud-microservice

# Build the container image
docker build -t quantum-cloud-microservice .

# Run the container on port 8000
docker run -d -p 8000:8000 --name qrng-api quantum-cloud-microservice
```

### Run Unit Tests Locally
```bash
pip install -r requirements.txt
python -m pytest -v
```

---

## 👨‍💻 Author
**Shyam R**  
* **GitHub:** [@Shyamcharan-007](https://github.com)  
* **LinkedIn:** [Shyam R](https://linkedin.com)
