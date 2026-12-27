"""Lemma 3.2 tested on every choice of witnesses in small instances that realize a two-level pair."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from construct import exact_instance, instance, quarter_parameters, realizes, transport_parameters

count = Counter()


def witnesses(items, C, size, value):
    """All feasible sets of a given size and value, one per choice of identical items."""
    kinds = sorted(set(items), reverse=True)
    number = [items.count(x) for x in kinds]
    out = []

    def go(i, left, room, need, taken):
        if left == 0:
            if need == 0:
                out.append(tuple(taken) + (0,) * (len(kinds) - i))
            return
        if i == len(kinds) or need < 0 or kinds[i][0] * left < need:
            return
        v, d = kinds[i]
        for t in range(min(number[i], left, room // d) + 1):
            go(i + 1, left - t, room - t * d, need - t * v, taken + [t])
    go(0, size, C, value, [])
    return kinds, out


def test(a, r, b, c, m, u, n, X, items, R, D):
    q, N, L = m + u, n * c, D - R
    assert N > q * a and m * a + u * b == q * r
    kinds, Ws = witnesses(items, D, q + n + 1, X + q * r + N)
    Ys = witnesses(items, R, q + 1, X + q * r)[1]
    Zs = witnesses(items, D, m + 1, X + m * a)[1]
    assert Ws and Ys and Zs
    short = [d <= L for _, d in kinds]
    for x in (i for i, (v, d) in enumerate(kinds) if v == X and d <= R):
        # Identical copies of one kind are matched greedily, so only instances whose
        # item worth X is unique in its kind are used for set operations.
        assert items.count(kinds[x]) == 1
        for W, Y in product(Ws, Ys):
            C = sum(t for t, (v, _) in zip(W, kinds) if v == c)
            j = n - C
            longs = sum(t for t, s in zip(W, short) if not s)
            K = [t if s and v != c and i != x else 0 for i, (t, s, (v, _)) in enumerate(zip(W, short, kinds))]
            E = longs if longs else 1
            if not longs:
                assert W[x] == 1
                count['terminal witnesses without a long item'] += 1
            size, value = sum(K), sum(t * v for t, (v, _) in zip(K, kinds))
            assert 0 <= j <= E - 1 and size == q + 1 - E + j
            assert all(t <= s for t, s in zip(K, Y)) and sum(t * d for t, (_, d) in zip(K, kinds)) < L
            assert all(r <= v <= a for t, (v, _) in zip(K, kinds) if t)
            assert value <= q * r - (E - 1 - j) * b
            if longs:
                assert X >= E * N - (E - 1) * r + j * (r - c)
            if E <= q:
                assert all(t == s for i, (t, s) in enumerate(zip(K, Y)) if short[i] and i != x)
            mu = E * a - (E - 1 - j) * b - j * c
            for Z in Zs:
                if E <= q:
                    for i, t in enumerate(Z):
                        if t and short[i] and i != x:
                            assert t <= K[i] and kinds[i][0] == a
                if E > q or not (n - max(1, j)) * c - u * b > 2 * mu:
                    continue
                count['with the pair test'] += 1
                assert not (Z[x] and short[x])
                long_z = [i for i, t in enumerate(Z) if not short[i] for _ in range(t)]
                t = len(long_z)
                assert t >= m + 1 - F((E - 1 - j) * m, u)
                assert all(kinds[f][0] + kinds[g][0] > 2 * mu for f, g in combinations(long_z, 2))
                left = [Z[i] - (W[i] if longs else int(i == x)) if not short[i] else 0 for i in range(len(Z))]
                outside = [i for i, t0 in enumerate(left) for _ in range(max(t0, 0))]
                bound = N + (t - E) * r + u * (r - b) + j * (r - c)
                assert all(kinds[f][0] + kinds[g][0] >= bound for f, g in combinations(outside, 2))
                count['pairs outside B'] += len(outside) * (len(outside) - 1) // 2
    count['instances'] += 1


for m, u in ((2, 1), (2, 2), (3, 1), (3, 2), (2, 3), (3, 3)):
    q = m + u
    for step in (F(1), F(1, 2)):
        c = F(6)
        b = c + step
        a = b + q * step
        r = (m * a + u * b) / q
        for n in (int(q * a / c) + 1, int(q * a / c) + 6):
            h, rho = [a] * m + [b] * u + [c] * n, [r] * q
            data = [quarter_parameters(h, rho), transport_parameters(h, rho, 1)[:4], transport_parameters(h, rho, 2)[:4]]
            for d in data:
                X = sum(d[1]) + sum(h)
                for shift in (F(0), F(5, 3)):
                    items, R, D = instance(h, rho, X + shift, *d)
                    assert realizes(items, R, D, h, rho, X + shift)
                    test(a, r, b, c, m, u, n, X + shift, items, R, D)
            if (m, u) == (2, 1) and n * c >= 2 * (a + r):
                X = F(3, 2) * n * c + a
                test(a, r, b, c, m, u, n, X, *exact_instance(a, r, b, c, n, X))
for key in sorted(count):
    print(key, count[key])
