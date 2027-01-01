# What shared randomness saves in collective phase programming

A controller knows a real angle θ modulo 2π. It can randomize privately, then send one of M messages to a processor about to receive arbitrary n-qubit data. The processor can apply any completely positive trace preserving map fixed by the message. Both ends may also know a seed with at most L outcomes, independent of θ and the data. The seed law and the lists of processors are design choices. There is no previous shared entanglement or quantum program. The output channel averages over the unrevealed randomness. The target is conjugation by exp(iθH) for H the Hamming weight operator. Charge the worst over θ of half the diamond norm from the target.

Let E be the infimum error. Uniformly along all sequences n ≥ 1 and M/n tending to infinity, for any fixed positive integer L,

```math
E=\frac{\pi^2}{12}\left(1+\frac{2}{L^2}\right)\frac{n^2}{M^2}\left(1+o(1)\right).
```

An unrestricted seed has coefficient π²/12, also attained in the limit for any L tending to infinity. A single fair bit cuts the leading error in half compared with private randomness alone. No deterministic implementation or disclosure of the random labels is required. Reading out the labels changes the problem.

## A controller that meets the bound

Set h=2π/M and δ=h/L. Partition the ML grid points into L classes by the residue of their index modulo L. A uniform seed selects the class, leaving M symbols. Each block of L consecutive points contains one representative of every class. With angles unwrapped around θ, take the two neighboring blocks (starts j and j+1) whose centers bracket θ. Use private interpolation probabilities 1−x,x so the mean of the centers equals θ. Send the label of the point of the shared class in the chosen block. On receipt perform n single-qubit phase rotations at this angle. This charges M labels, L seed values, exact classical angle arithmetic and calibrated rotations. A finite-precision realization can reserve additive half-diamond tolerance n times the largest single-gate tolerance, plus the total variation in the rounding probabilities. No data access is needed before the message.

The angle offset has mean zero and variance δ²[(L²−1)/12+x(1−x)], at most h²(1+2/L²)/12. The channel derivative is the commutator with i(H−nI/2), of diamond norm at most n. The second derivative has norm at most n² by composition, including on arbitrary references. Taylor's integral remainder and the vanishing mean give half-diamond error at most n² times the variance divided by four. This bound is finite, with no small-offset assumption.

## A concrete programming budget

For n=10 and M=1,000, the variance bound gives half-diamond error at most 0.000247 with private rounding. A fair shared bit gives at most 0.000124. These finite upper bounds round up. The matching optimality claim is asymptotic.

Continue with [localization and the finite-seed bound](arcs.md).

[Overview](../README.md) · [Model and theorem](result.md) · [Localization and the finite-seed bound](arcs.md) · [Sources](../references/README.md)
