# Single-Qubit Gates & Bloch Sphere

## Project Overview

This project demonstrates how single-qubit quantum gates work using Python and Qiskit. It visualizes quantum states on the Bloch Sphere and studies how different gates change qubit states.

## Technologies Used

- Python 3
- Qiskit
- Qiskit Aer
- NumPy
- Matplotlib

## Quantum Gates Implemented

- Pauli-X Gate
- Pauli-Y Gate
- Pauli-Z Gate
- Hadamard Gate

## Experiments

1. Testing the X gate on |0⟩ and |1⟩.
2. Applying Y and Z gates.
3. Visualizing quantum states on the Bloch Sphere.
4. Applying the Hadamard gate.
5. Testing the H-Z-H sequence.
6. Testing gate-pair cancellation (X-X and H-H).
7. Comparing |+⟩ and |−⟩ superposition states.

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Run the main Python file:

```bash
python main.py
```

Select an experiment from the menu to execute it.

## Results

- X gate changes |0⟩ to |1⟩.
- Y gate changes the qubit state with a phase factor.
- Z gate changes the relative phase.
- Hadamard creates superposition.
- H-Z-H behaves like an X gate.
- X-X and H-H return the qubit to its original state.
- |+⟩ and |−⟩ can be distinguished using a final Hadamard gate.

## Learning Outcomes

- Understanding single-qubit quantum gates.
- Learning quantum superposition and relative phase.
- Visualizing quantum states using the Bloch Sphere.
- Understanding quantum measurement probabilities.
- Working with Qiskit and Python.

## Author

MAHANTESH SHIVANAND MADIWAL

MCA Student | Python & Quantum Computing Learner
