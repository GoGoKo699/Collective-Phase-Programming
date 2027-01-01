"""Finite checks of the clock error, interpolation and alphabet obstruction."""

from cmath import exp
from math import comb, fsum, pi, sqrt


def coherence(n):
    roots = [sqrt(comb(n, k) / 2**n) for k in range(n + 1)]
    deficit = fsum((x - y)**2 for x, y in zip([0] + roots, roots + [0])) / 4
    weights = [a * b for a, b in zip(roots, roots[1:])]
    assert abs((1 - fsum(weights)) / 2 - deficit) < 2e-15
    return roots, weights, deficit


def interpolation(n, m):
    roots, _, floor = coherence(n)
    estimates = [2 * pi * j / (n + 2) for j in range(n + 2)]
    step = 2 * pi / m
    rounded = []
    for angle in estimates:
        j, x = divmod(angle / step, 1)
        rounded.append((1 - x) * exp(1j * j * step) + x * exp(1j * (j + 1) * step))
    for i in range(97):
        theta = 2 * pi * i / 97
        prob = [abs(sum(a * exp(1j * k * (theta - phi))
                        for k, a in enumerate(roots)))**2 / len(estimates)
                for phi in estimates]
        assert abs(fsum(prob) - 1) < 1e-12
        error = abs(sum(p * z for p, z in zip(prob, rounded)) - exp(1j * theta)) / 2
        assert error <= floor + pi**2 / (4 * m**2) + 1e-12


def block_test(n, m):
    """Group the rows of a Fourier isometry into m outcome blocks."""
    _, weights, _ = coherence(n)
    d = n + 1
    # Rows in each block have orthogonal coordinates, not a coherent sum.
    blocks = [(j * m) // d for j in range(d)]
    rows = [[exp(-2j * pi * j * k / d) / sqrt(d) for k in range(d)]
            for j in range(d)]
    modes = [0j] * m
    for j, row in enumerate(rows):
        modes[blocks[j]] += sum(w * row[k].conjugate() * row[k+1]
                                for k, w in enumerate(weights))
    phase = [z.conjugate() / abs(z) if abs(z) > 1e-14 else 1 for z in modes]
    u = [[rows[j][k] * phase[blocks[j]]**k for j in range(d)] for k in range(d)]
    steps = [fsum(abs(x - y)**2 for x, y in zip(u[k], u[k+1])) for k in range(n)]
    deficit = fsum(weights) - sum(map(abs, modes))
    assert abs(deficit - fsum(w * t for w, t in zip(weights, steps)) / 2) < 1e-12
    for size in range(m + 1, d + 1):
        a = (d - size) // 2
        deviation = fsum(abs(x - y)**2 for k in range(a, a + size)
                         for x, y in zip(u[k], u[a]))
        assert size - m <= deviation + 1e-12
        assert deviation <= size**2 * fsum(steps[a:a + size - 1]) + 1e-12
        minimum = min(weights[a:a + size - 1])
        assert deficit / 2 + 1e-12 >= minimum * (size - m) / (4 * size**2)


def check():
    for n in (1, 2, 5, 11, 19):
        for m in (1, 2, 3, 7, 13):
            interpolation(n, m)
        for m in range(1, n + 2):
            block_test(n, m)
    scaled = [4 * n * coherence(n)[2] for n in (64, 128, 256, 512)]
    assert abs(scaled[-1] - 1) < 0.005
    print("PASS: rounded clocks and grouped Fourier columns. 4N times the clock error:",
          ", ".join(f"{x:.6f}" for x in scaled))


if __name__ == "__main__":
    check()
