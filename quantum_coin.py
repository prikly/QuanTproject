"""Quantum Coin Flip / Random Bit Generator (Handbook, Beginner Project 2).

H|0> = (|0> + |1>)/sqrt(2), so measuring gives 0 or 1 with 50% probability each.
AI disclosure: written with the help of Claude (Anthropic).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save images without needing a display
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

SHOTS = 1024
OUT = Path(__file__).parent / "results"


def coin_circuit(n=1):
    """n independent quantum coins: a Hadamard on each qubit, then measure."""
    qc = QuantumCircuit(n)
    qc.h(range(n))  # superposition
    qc.measure_all()  # collapse to classical bits
    return qc


def run(qc, shots):
    """Simulate the circuit and return one bitstring per shot, in order."""
    result = StatevectorSampler().run([qc], shots=shots).result()
    return result[0].data.meas.get_bitstrings()


def random_int(low, high):
    """Uniform integer in [low, high] using quantum bits."""
    span = high - low + 1
    n = max(1, (span - 1).bit_length())
    while True:
        value = int(run(coin_circuit(n), 1)[0], 2)
        if value < span:  # rejection sampling: avoids modulo bias
            return low + value


def save_histogram(bits, labels, title, filename):
    counts = [bits.count(label) for label in labels]
    plt.figure(figsize=(7, 4))
    plt.bar_label(plt.bar(labels, counts))
    plt.axhline(len(bits) / len(labels), color="red", linestyle="--", label="ideal")
    plt.title(title)
    plt.xlabel("Outcome")
    plt.ylabel("Counts")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=150)
    plt.close()


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # for circuit box characters
    OUT.mkdir(exist_ok=True)

    # 1. Build and show the circuit
    qc = coin_circuit()
    print("Circuit:")
    print(qc.draw(output="text"))
    qc.draw(output="mpl", filename=str(OUT / "circuit.png"))

    # 2. Flip many times and check the 50/50 balance
    bits = run(qc, SHOTS)
    print(f"\n{SHOTS} coin flips:")
    for outcome in ("0", "1"):
        count = bits.count(outcome)
        print(f"  {outcome}: {count} ({100 * count / SHOTS:.1f}%)")
    save_histogram(bits, ["0", "1"], f"Quantum coin, {SHOTS} shots", "coin.png")

    # 3. Combine bits into a number
    byte = "".join(run(qc, 8))
    print(f"\nRandom 8-bit string: {byte} = {int(byte, 2)}")

    # 4. Extension: 3 qubits give 8 equally likely outcomes
    triples = run(coin_circuit(3), SHOTS)
    labels = [format(i, "03b") for i in range(8)]
    save_histogram(triples, labels, f"3 qubits, {SHOTS} shots", "three_qubits.png")

    # 5. Extension: a fair six-sided die
    print("Five dice rolls:", [random_int(1, 6) for _ in range(5)])

    print(f"\nImages saved in: {OUT}")


if __name__ == "__main__":
    main()
