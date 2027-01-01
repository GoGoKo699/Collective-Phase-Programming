# Localization and the finite-seed bound

[Overview](../README.md) · [Model and theorem](result.md) · [Localization and the finite-seed bound](arcs.md) · [Sources](../references/README.md)

## Why a processor outside the phase family cannot help

Write a=n/M. An achievable error bounded by C a² suffices for the converse, since the construction supplies one. On one data basis vector per charge use a pure superposition with charge law

```math
p=(1-a)\frac{\delta_0+\delta_n}{2}+a\,\mathrm{Uniform}\{0,\ldots,n\}.
```

Let Pθ be its ideal pure output projector. For any seed and symbol the actual fixed output on this input is a state ρ. Set fρ(θ)=1−Tr(Pθρ), and let tρ minimize fρ on the circle. Averaging the errors f over all symbols and seeds gives at most the half-diamond guarantee by measuring Pθ. Thus the seed-weighted sum of each list's minimum f at every θ is at most the guarantee.

Here is the uniform localization step. For fρ(θ) ≤ b=a^(3/2), both Pθ and Pt have success at least 1−b on ρ. The largest eigenvalue of (Pθ+Pt)/2 gives

```math
\left|\sum_{k=0}^n p_k e^{ik(\theta-t)}\right|\ge 1-2b.
```

The uniform component implies that the modulus of the normalized Dirichlet sum tends to one because b/a tends to zero. Consequently n d(θ,t) tends to zero, with d circular distance. Indeed, for fixed n the equality set consists only of a full turn. For n growing, if n d diverges, the formula |sin((n+1)d/2)|/((n+1)|sin(d/2)|) tends to zero. For n d tending to a finite positive limit the limiting absolute sinc is strictly smaller than one.

Through the short arc from t to θ, the trace norm distance of ρ to the ideal projector is o(1) by the pure-state trace distance bound at t and n d=o(1). The second derivative satisfies

```math
f_\rho''(s)=-\mathrm{Tr}(P_s''\rho)=2\,\mathrm{Var}_p(H)+o(n^2)=(1-o(1))\frac{n^2}{2}.
```

For this equality, replace ρ by Ps with cost bounded by n² times the trace distance in norm, using the double commutator. The diagonal identity follows by differentiating the pure overlap. Since fρ'(t)=0, every small-error point satisfies

```math
f_\rho(\theta)\ge (1-o(1))\frac{n^2}{4}d(\theta,t_\rho)^2.
```

All little-o bounds above depend only on a. Using endpoints alone would identify θ with θ+2π/n and invalidate localization.

## Counting the pieces of the circle

For fixed L discard seeds with probability below C a²/b. Their total mass vanishes. For each retained seed the best f is ≤ b at every θ. Normalize retained weights w and let Q(θ) be the weighted sum of squared distances to the nearest tρ in each retained list. Then E for this protocol is at least (1−o(1))n² max Q/4. In each list with at most M distinct sites, the mean squared nearest distance is at least h²/12, by integrating over gaps (a gap g contributes g³/12 before dividing by 2π) and Jensen. The same lower bound holds for the mean of Q.

Cut the circle at all nearest-site changes, including antipodal cut points of one-site lists. There are at most LM intervals. On each interval Q is a quadratic of second derivative two. Its integral falls short of that of its chord by length cubed divided by six. Chords lie below max Q. Jensen now gives max Q ≥ h²/12 + h²/(6L²). This accounts for the full cost of finite common randomness, even for unequal seed probabilities, arbitrary encoders and dissipative processors.

For unrestricted seeds use uniform θ. For u ≤ b, the small-error estimate bounds the length where a given processor has f ≤ u by (1+o(1))4√u/n. Within a seed the chance of a best f ≤ u is at most (1+o(1))2M√u/(π n). Integrating the complementary probability from zero to the square of the reciprocal prefactor gives mean error at least (1−o(1))π²a²/12 for every seed. Averaging proves the claim, since worst error dominates mean. This also covers growing L by the finite construction.

[Reproduction and finite checks](../verification/README.md)
