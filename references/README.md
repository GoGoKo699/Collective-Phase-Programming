# Scientific context

Hashimoto, Yoshida and Murao, [Barycentric programming: Classical realization of programs for universal quantum processors](https://arxiv.org/abs/2611.02441), give the randomized classical discretization principle and the leading bit scaling for smooth families. Akibue, Kato and Tani, [Probabilistic unitary synthesis with optimal accuracy](https://arxiv.org/abs/2301.06307), study optimal probabilistic approximation from gates. Yang, Renner and Chiribella, [Optimal universal programming of unitary gates](https://arxiv.org/abs/2007.10363), treat quantum programs. The result here concerns the finite shared-seed penalty, uniform in the growing charge range, against arbitrary classical-message decoders. That known-angle theorem assumes classical labels and no prior shared entanglement.

## The measured clock

Van Dam, D’Ariano, Ekert, Macchiavello and Mosca, [Optimal phase estimation in quantum networks](https://arxiv.org/abs/0706.4412), analyze optimal Fourier measurements for phase estimation. The [clock calculation](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/6ab9ebe35260bb6c3fedcb5b8f0d4c44e8cd2aba/science/offsets.md) gives a finite phase estimate with the required first moment. In the [single-gate task](../science/clock-alphabet.md) the controller privately interpolates this estimate. A lower bound on the additional channel error under an alphabet cap follows from the [measurement columns](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/main/science/clock-floor.md), including when each seed allows a different measurement.

## Background reading

[John Watrous, The Theory of Quantum Information, Cambridge University Press (2018), Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

Section 3.3 connects the completely bounded trace norm to channel discrimination with a reference. Here half that norm measures the largest observable change after averaging the program labels. The next step uses one test input with a weak background on all charge sectors.

[Overview](../README.md) · [Model](../science/result.md) · [Learning guide](../learning/README.md)
