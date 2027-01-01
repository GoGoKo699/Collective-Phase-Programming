# What shared randomness saves in collective phase programming

One shared bit halves the leading error when a controller sends one of M messages to program the same phase on n qubits. The controller knows the angle. Every input, including data entangled with a reference, must be handled.

For M much larger than n and a fixed shared seed of L possible values, the best worst-case half-diamond error is

```math
E=\frac{\pi^2}{12}\left(1+\frac{2}{L^2}\right)\frac{n^2}{M^2}\left(1+o(1)\right).
```

One seed value gives private randomization alone. Two give half its leading error. Arbitrary shared randomness can reduce the coefficient to one third of its private value. The offset is hidden from the output user. An exact angle and calibrated rotations are available to the controller and processor respectively.

## How it works

The controller interpolates between neighboring blocks of angles. The shared seed chooses one residue class across the blocks. This preserves the desired mean and reduces the largest variance. A broad but weak charge component in the converse rules out confusion between distinct phase windings.

## Read and reproduce

- [Model and main result](science/result.md)
- [Localization and the finite-seed bound](science/arcs.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later.

## When the controller receives a quantum clock

N identical equatorial qubits carry an unknown angle. The controller now sends one of M classical messages for **one** later data qubit. The controller can match the unrestricted clock’s leading worst-case half-diamond error 1/(4N) if and only if M/√N tends to infinity. This remains necessary with unlimited hidden shared randomness.

[Quantum-Phase-Programming-Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost) supplies the clock coherence bound and the exact finite threshold of N+1 messages with one shared bit or N+2 without sharing. Here the measured angle can be interpolated privately. A bound on orthogonal measurement columns shows why no fixed multiple of √N messages suffices for the leading coefficient.

[Proof and model](science/clock-alphabet.md) · [Finite check](verification/check_clock_alphabet.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
