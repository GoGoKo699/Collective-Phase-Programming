# How many messages preserve the accuracy of a quantum clock?

Replace the [known angle](result.md) by N identical clock qubits, each in the state with amplitudes 1 and exp(iθ) divided by √2. The controller measures them and sends one of M classical labels before the data arrive. The processor receives one data qubit and applies an arbitrary channel specified by the label and an optional shared seed. The seed is independent of θ and the data, and hidden from the user. There is no entanglement or quantum link between controller and processor. Average over internal randomness, require a physical output on every run and charge worst-case half-diamond distance from the phase gate diag(1, exp(iθ)).

Let E denote the least error and let E₀ denote the optimum with the whole quantum clock available at the processor. Then, even with unlimited shared randomness,

```math
E_0\sim\frac{1}{4N},\qquad
\frac{E}{E_0}\longrightarrow 1
\quad\Longleftrightarrow\quad
\frac{M}{\sqrt N}\longrightarrow\infty .
```

The sufficient direction uses private randomization alone. At each finite N exact equality needs N+2 messages without a shared seed or N+1 with one fair bit. The [finite theorem in Quantum-Phase-Programming-Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/main/science/clock-floor.md) proves those thresholds. Here we quantify how close a smaller alphabet can come.

## A clock and two neighbors

For the binomial probabilities pₖ of the clock charge k, set

```math
p_k=2^{-N}\binom Nk,\qquad
w_k=\sqrt{p_kp_{k+1}},\qquad
B=\sum\nolimits_{k=0}^{N-1} w_k,\qquad E_0=(1-B)/2 .
```

The [first harmonic of the clock](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/6ab9ebe35260bb6c3fedcb5b8f0d4c44e8cd2aba/science/results.md) is a weighted shift of trace norm B. No physical channel can amplify it. The [phase measurement](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/6ab9ebe35260bb6c3fedcb5b8f0d4c44e8cd2aba/science/offsets.md) on N+2 equally spaced angles gives the ideal coherence times B if its angle is applied directly. The Bell test below and the off-diagonal projection of diamond norm one give the stated optimum.

To find its leading term, extend p by zero. The sum over consecutive charges of the squared differences of √p equals 2(1−B). For t = k−N/2 with |t| ≤ N/4,

```math
\sqrt{p_{k+1}/p_k}-1
=\sqrt{\frac{N-k}{k+1}}-1
=-\frac{2t+1}{N}+O\!\left(\frac{1+t^2}{N^2}\right).
```

The remaining squared differences sum to exponentially little by the binomial tail bound. Under p, the mean of (2t+1)² is N+1 and the fourth moment of t is O(N²). Squaring and averaging the expansion gives 2(1−B) = 1/N + O(N⁻³ᐟ²), by Cauchy–Schwarz on the cross term.

The measured angle is known to the controller. Use [private interpolation](result.md) between its two neighboring message angles on a uniform M-point circle. The unwrapped offset has zero conditional mean and variance at most π²/M². Taylor expansion of the unit complex exponential bounds the change in the coherence multiplier by half this variance. Both averaged channels preserve populations, so the half-diamond error increases by at most π²/(4M²). This proves sufficiency. The processor receives only the M-symbol label.

## A limit on the number of orthogonal columns

Write y(θ) for the 1,0 entry produced by the channel on the matrix unit with one in position 1,0. A Bell input has the corresponding off-diagonal entry y(θ)/2 between 11 and 00. An observable coupling these two states with the matching phase has operator norm one. Consequently the error is at least half the maximum distance from y(θ) to exp(iθ), hence at least half of one minus the real first Fourier coefficient of y.

For one seed let Fⱼ be the clock measurement effects for the messages. The columns

```math
v_k=\bigoplus\nolimits_{j=1}^{M}\sqrt{F_j}|k\rangle
```

are orthonormal by completeness. Let D multiply block j by a unit phase chosen to make the sum over k of wₖ times the inner products of consecutive columns in that block real and nonnegative after multiplication. Set uₖ = Dᵏvₖ. The actual coherence factor of each decoder has modulus at most one by trace norm contraction. Replacing each by the aligning phase only increases the real first coefficient. Thus its deficit from B is at least

```math
B-\sum\nolimits_{k=0}^{N-1} w_k\mathrm{Re}\,\langle u_k,u_{k+1}\rangle
=\tfrac12\sum\nolimits_{k=0}^{N-1} w_k\|u_{k+1}-u_k\|^2 .
```

This is the [clock coherence inequality](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/main/science/clock-floor.md). The alignment is a bound and grants the controller no information about θ.

Take K consecutive charges starting at a, with 2 ≤ K ≤ N+1. Write w for the minimum of the K−1 internal weights. Applying any integer power of D to uₐ keeps it within the span S of its M separate blocks. Since the original columns are orthonormal, the sum of their squared projections onto S over this interval is at most M. The distance from vₖ to S is at most the norm of vₖ − D⁻ᵏuₐ, which equals the norm of uₖ − uₐ. Hence

```math
K-M \ \le\ \sum\nolimits_{k=a}^{a+K-1}\|u_k-u_a\|^2
\ \le\ K^2\sum\nolimits_{k=a}^{a+K-2}\|u_{k+1}-u_k\|^2 .
```

The last bound follows by telescoping and Cauchy–Schwarz. It holds separately for every seed. Averaging the deficit and applying the Bell test yields the finite estimate

```math
E-E_0\ \ge\ \frac{w\max(0,K-M)}{4K^2}.
```

If M ≤ C√N on a subsequence for any fixed C, take the central K = ceil(2(C+1)√N) charges. For sufficiently large N they fit, and Stirling's formula gives w at least a positive constant depending only on C divided by √N, uniformly on this interval. The estimate forces a positive excess of order at least 1/N there. Thus no fixed multiple of √N reaches the leading clock coefficient. This proof leaves the optimal excess coefficient at a given fixed ratio unresolved.

[Finite checks](../verification/check_clock_alphabet.py) · [Learning route](../learning/README.md) · [Overview](../README.md)
