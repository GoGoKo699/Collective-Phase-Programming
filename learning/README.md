# Learning guide

## Source bridge

[John Watrous, The Theory of Quantum Information, Cambridge University Press (2018), Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

Section 3.3 connects the completely bounded trace norm to channel discrimination with a reference. Here half that norm measures the largest observable change after averaging the program labels. The next step uses one test input with a weak background on all charge sectors.

The first 10 milestones develop the background needed to answer “What can a shared seed change?” The last 20 connect the mechanism and its limits to the question “How much does one shared bit buy?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | What does a phase rotation change? | Separate the phase of an excited amplitude from the populations measured in the computational basis. [Model](../science/result.md) |
| M02 · M01 | How does one angle act on n qubits? | Use the number of excited qubits as the eigenvalue of the generator. [Model](../science/result.md) |
| M03 · M02 | Why are n plus one charges sufficient? | Collapse each degeneracy to one vector when constructing a discrimination input. [Model](../science/result.md) |
| M04 · M03 | What makes a processor classical at its input? | An angle-dependent probability distribution selects one of M fixed channels for each seed. [Model](../science/result.md) |
| M05 · M04 | Who knows the random labels? | Average the hidden choices before any user tests the resulting channel. [Model](../science/result.md) |
| M06 · M05 | Why include a reference? | Allow a discrimination experiment that retains a system entangled with the data. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M07 · M06 | What does the half-diamond error bound? | Translate a channel distance into a change in the probability of any binary event. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M08 · M07 | Why might rounding coherently accumulate error? | An error in angle is multiplied by n between the extreme charge sectors. [Model](../science/result.md) |
| M09 · M08 | What does private randomization already achieve? | Use interpolation to cancel first-order bias and recognize the quadratic regime. [Context](../references/README.md) |
| M10 · M09 | What can a shared seed change? | Distinguish the number of available messages per seed from the number of physical angles across seeds. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M11 · M10 | How fine is the combined angular grid? | Partition a circle of ML grid points by their residues modulo L. [Model](../science/result.md) |
| M12 · M11 | What is special about consecutive blocks? | Every block has exactly one point per shared residue class. [Model](../science/result.md) |
| M13 · M12 | How are two blocks enough? | Bracket the desired angle between neighboring block centers and interpolate their probabilities. [Model](../science/result.md) |
| M14 · M13 | Where does the variance come from? | Add the within-block spread to the variance of the selected center. [Check](../verification/README.md) |
| M15 · M14 | Why does centering the generator help? | Subtract a scalar identity so twice the operator norm equals the charge diameter. [Model](../science/result.md) |
| M16 · M15 | How is channel curvature bounded? | Apply the commutator twice even when a spectator reference is present. [Model](../science/result.md) |
| M17 · M16 | How does the upper bound follow? | Use the mean-zero offset in Taylor's formula and divide the diamond norm by two. [Model](../science/result.md) |
| M18 · M17 | Why is a cat state insufficient for the converse? | An endpoint superposition repeats every full turn divided by n. [Proof](../science/arcs.md) |
| M19 · M18 | What changes when all charges have small support? | The uniform background distinguishes angles that the two endpoints identify. [Proof](../science/arcs.md) |
| M20 · M19 | How can one challenge arbitrary output channels? | Test only their output on the chosen pure superposition against its ideal image. [Proof](../science/arcs.md) |
| M21 · M20 | What does a low error at two angles imply? | Bound the largest eigenvalue of the average of two rank-one projectors. [Proof](../science/arcs.md) |
| M22 · M21 | Why are low-error sets localized? | Use the normalized Dirichlet sum away from zero and its sinc limit near zero. [Proof](../science/arcs.md) |
| M23 · M22 | How is curvature recovered without assuming unitary decoding? | Compare the actual state on the short arc with the nearby ideal projector. [Proof](../science/arcs.md) |
| M24 · M23 | Why is distance to a minimizing angle enough? | Stationarity removes the linear term and positivity controls the constant term. [Proof](../science/arcs.md) |
| M25 · M24 | Which seed values can be discarded? | For fixed L bound the total mass of seeds too rare to enforce uniform localization. [Proof](../science/arcs.md) |
| M26 · M25 | What does each remaining seed contribute? | Integrate squared distance to the closest site across its angular gaps. [Proof](../science/arcs.md) |
| M27 · M26 | Why are there at most LM quadratic pieces? | Count nearest-site transitions across all retained grids including one-site cuts. [Proof](../science/arcs.md) |
| M28 · M27 | How does a mean bound become a worst-case bound? | Compute the integral between each quadratic piece and its endpoint chord. [Proof](../science/arcs.md) |
| M29 · M28 | What changes for unrestricted shared randomness? | Integrate the small-error covering probability instead of discarding rare seeds. [Proof](../science/arcs.md) |
| M30 · M29 | How much does one shared bit buy? | Evaluate the coefficient for one and two seed values and compare with unlimited sharing. [Model](../science/result.md) |

## Applying the interpolation argument to a measured clock

Return to M04, M06 and M17 with John Watrous, *The Theory of Quantum Information* (Cambridge, 2018). In [§2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), use measurement completeness to show that stacking the square roots of the effects gives an isometry. In [§3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), test the averaged channel on a Bell pair. The estimate can be rounded with the same private rule as a known angle.

Why can a large shared seed fail to help? In the [clock argument](../science/clock-alphabet.md) follow one seed through the column bound before taking the average. Compare the dimension of the span of one vector’s message blocks with the number of central charges. Use the [grouped Fourier example](../verification/check_clock_alphabet.py) to see the loss directly.

[Overview](../README.md) · [Scientific context](../references/README.md)
