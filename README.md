Containerized Hybrid Quantum-Classical Microservice

📌 Overview

Traditional web and mobile applications cannot execute quantum circuits directly because quantum hardware operates in specialized cloud environments. This project implements a cloud-native hybrid quantum-classical backend microservice using Python, FastAPI, IBM Qiskit, and Docker.
It exposes quantum simulation capabilities over standard REST APIs, enabling classical applications to request true quantum-simulated random numbers and Bell State entanglement distributions on demand—backed by automated Pytest verification, GitHub Actions CI/CD, and live cloud deployment on Render.

🚀 Live Public Endpoints

• Interactive Swagger UI: https://quantum-cloud-microservice.onrender.com/docs
• Health Check: https://quantum-cloud-microservice.onrender.com/health
• Quantum Entanglement (500 shots): https://quantum-cloud-microservice.onrender.com/quantum-entangle/500
• Quantum Random Number Generator (8 qubits): https://quantum-cloud-microservice.onrender.com/quantum-random/8
(Note: Hosted on Render's free tier—initial requests after 15 minutes of inactivity may take ~30–50 seconds for container cold start).

🏗️ System & CI/CD Architecture

Show Code
Download diagram SVG

⚛️ API Endpoints & Real-World Use Cases


Method	Endpoint	Input Limits	Quantum Concept	Real-World Use Case
GET
	/health	None	Service Health	Load balancer & container readiness monitoring
GET
	/quantum-random/{num_bits}	1 to 16 qubits	Superposition (H gates)	Generating unpredictable cryptographic keys & session tokens
GET
	/quantum-entangle/{shots}	10 to 10,000 shots	Bell State Entanglement (H + CNOT)	Verifying quantum channel integrity (00 / 11 states) & circuit benchmarking

⚛️ API Endpoints & Real-World Use CasesExport to Sheets

📁 Repository Structure

Show Code
Download diagram SVG

🛠️ Local Setup & Docker Execution


Run with Docker

bash
# Clone the repository
git clone https://github.com/Shyamcharan-007/Quantum-cloud-microservice.git
cd Quantum-cloud-microservice

# Build the container image
docker build -t quantum-cloud-microservice .

# Run the container on port 8000
docker run -d -p 8000:8000 --name qrng-api quantum-cloud-microservice
Use code with caution.

Run Unit Tests Locally

bash
pip install -r requirements.txt
python -m pytest -v
Use code with caution.

👨‍💻 Author

Shyam R
• GitHub: @Shyamcharan-007
• LinkedIn: Shyam R
