"""Finite checks for Collective Phase Programming. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

from fractions import Fraction as F
for L in range(1, 17):
    for t in range(101):
        x = F(t, 100)
        p = [F(0) for j in range(L + 1)]
        for j in range(L):
            p[j] += (1 - x) / L
            p[j + 1] += x / L
        assert sum(p) == 1
        assert all((sum((p[k] for k in range(j, L + 1, L))) == F(1, L) for j in range(L)))
        mean = x + F(L - 1, 2)
        assert sum((k * y for k, y in enumerate(p))) == mean
        var = sum((y * (k - mean) ** 2 for k, y in enumerate(p)))
        assert var == F(L * L - 1, 12) + x * (1 - x)
        assert var <= F(L * L + 2, 12)
        if L > 1 and t == 50:
            assert var > F(1, 4)
print('1616 exact distributions across 16 seed sizes, residue marginals, mean and variance passed.')

# Independent check of the lower-bound geometry on unequal, shifted codebooks.
# Integrate the squared-distance functions on their common Voronoi partition.
def chord_check(lists, weights):
    sites = [sorted(F(x, 24) for x in row) for row in lists]
    knots = sorted({
        ((u + v) / 2) % 1
        for row in sites
        for u, v in zip(row, row[1:] + [row[0]+1])
    })
    def squared_distance(t, row):
        return min(min((t-u) % 1, (u-t) % 1)**2 for u in row)
    def total(t):
        return sum(w*squared_distance(t, row) for w, row in zip(weights, sites))
    area = F(0)
    for a, b in zip(knots, knots[1:] + [knots[0]+1]):
        mid = (a+b)/2
        exact = (b-a)*(total(a) + 4*total(mid) + total(b))/6
        chord = (b-a)*(total(a)+total(b))/2
        assert chord-exact == (b-a)**3/6
        area += exact
    M = max(map(len, sites))
    assert area >= F(1, 12*M*M)
    assert max(map(total, knots)) >= area + F(1, 6*M*M*len(lists)**2)
    return max(map(total, knots))

assert chord_check([[0, 8, 16], [4, 12, 20]], [F(1,2)]*2)==F(1,72)
assert chord_check([[1, 10, 14], [3, 17]], [F(1,3), F(2,3)])>F(1,72)
print("The integrated squared-distance bound is tight on shifted grids and strict on unequal grids.")
