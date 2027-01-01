# Finite checks

Use Python 3.10 or later. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
1616 exact distributions across 16 seed sizes, residue marginals, mean and variance passed.
The integrated squared-distance bound is tight on shifted grids and strict on unequal grids.
```

The arithmetic check enumerates 1,616 rational distributions across 16 seed sizes. It verifies the conditional residue frequencies, the first two moments and the worst variance. Dropping the contribution from the spread within a block gives the wrong variance even at the midpoint. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/arcs.md)

## Classical messages from a clock

Run `python3 verification/check_clock_alphabet.py` with the standard library. The [script](check_clock_alphabet.py) reconstructs phase measurement probabilities and rounds the measured angle between neighboring labels. Grouped Fourier rows give examples of measurements with multiple dimensions per label. The tests check the coherence deficit, projection and telescoping inequalities in the [message bound](../science/clock-alphabet.md). They also compute 4N times the clock error for N = 64, 128, 256 and 512.

```text
PASS: rounded clocks and grouped Fourier columns. 4N times the clock error: 0.996314, 0.998101, 0.999037, 0.999515
```

These finite calculations illustrate the normalization. The necessity of a diverging ratio follows from the uniform bound on every central charge interval.
