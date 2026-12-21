from fastapi import FastAPI, HTTPException
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

app = FastAPI(
    title="Hybrid Quantum-Classical Microservice",
    description="Containerized Quantum Circuit API powered by IBM Qiskit & FastAPI",
    version="1.0.0"
)
simulator = AerSimulator()

@app.get("/")
def root():
    return {
        "service": "Quantum Cloud Microservice",
        "status": "healthy",
        "endpoints": ["/health", "/quantum-random/{num_bits}", "/quantum-entangle/{shots}"]
    }

@app.get("/health")
def health_check():
    return {"status": "ok", "backend": "Qiskit AerSimulator"}

@app.get("/quantum-random/{num_bits}")
def generate_quantum_random(num_bits: int = 8):
    if num_bits < 1 or num_bits > 16:
        raise HTTPException(status_code=400, detail="Choose between 1 and 16 qubits")

    qc = QuantumCircuit(num_bits, num_bits)
    qc.h(range(num_bits))  # Apply Hadamard gates for quantum superposition
    qc.measure(range(num_bits), range(num_bits))

    result = simulator.run(qc, shots=1).result()
    binary_str = list(result.get_counts().keys())[0]

    return {
        "algorithm": "Quantum Random Number Generator (Superposition)",
        "qubits_used": num_bits,
        "binary_result": binary_str,
        "random_integer": int(binary_str, 2)
    }

@app.get("/quantum-entangle/{shots}")
def simulate_bell_state(shots: int = 1000):
    if shots < 10 or shots > 10000:
        raise HTTPException(status_code=400, detail="Choose between 10 and 10000 shots")

    # Create a 2-qubit Bell State (Quantum Entanglement)
    qc = QuantumCircuit(2, 2)
    qc.h(0)          # Put Qubit 0 in superposition
    qc.cx(0, 1)      # Entangle Qubit 0 and Qubit 1 using CNOT gate
    qc.measure([0, 1], [0, 1])

    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()

    return {
        "algorithm": "Bell State Quantum Entanglement",
        "total_shots": shots,
        "measurement_counts": counts,
        "circuit_diagram": str(qc.draw(output="text"))
    }
