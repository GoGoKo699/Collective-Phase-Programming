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
