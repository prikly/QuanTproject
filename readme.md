# Quantum Coin Flip / Random Bit Generator

**Level:** Beginner (Handbook Project 2)

## Problem
Ordinary software random numbers come from a deterministic formula. This project generates random bits from quantum superposition and measurement.

## Concepts
- **Qubit:** starts in state |0>.
- **Hadamard gate (H):** puts |0> into an equal superposition of 0 and 1.
- **Measurement:** collapses the qubit to 0 or 1, each with 50% probability.
- **Shots:** repeated runs used to see the distribution.

## Run
Requires Python 3.10+ and internet access for the first install.
- Windows: double-click `start_win.bat`
- Linux: `bash start_linux.sh`

## Output
The terminal shows the circuit, coin counts, a random 8-bit number and dice rolls. The `results/` folder gets `circuit.png`, `coin.png` and `three_qubits.png`.

## Expected results
Counts are close to 50/50 (and close to 1/8 each for 3 qubits). They differ slightly on every run because of sampling.

## Limitation
This uses a simulator, which samples with a classical pseudo-random generator. It demonstrates the method, but true quantum randomness needs real quantum hardware.

## Acknowledgements
- Based on Project 2 of the Quantum Computing Internship Handbook (reference: Qiskit Community Tutorials, Random Number Generation).
- Built with Qiskit and Matplotlib.
- Written with the help of Claude (Anthropic), an AI tool.
