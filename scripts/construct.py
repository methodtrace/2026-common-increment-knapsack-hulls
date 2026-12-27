"""The instances of the paper, built from its text, and an exact check of both hulls.

Lists are nonincreasing and rational. Arithmetic is exact. Standard library only.
Run with --h and --rho to print an instance for one pair.
"""
from fractions import Fraction as F
from math import ceil, isqrt, lcm


def prefix(a, n):
    out = [F(0)]
    for i in range(n):
        out.append(out[-1] + (a[i] if i < len(a) else 0))
    return out


def dominant(h, rho):
    n = max(len(h), len(rho))
    return all(x >= y for x, y in zip(prefix(h, n), prefix(rho, n)))


def quarter_parameters(h, rho):
    """Theorem 5.2: light items (g), block values (y) and the two counts e_j, e'_j."""
    p, k = len(h), min(len(h), len(rho))
    skipped = set() if k == 1 else {k - 1} | set(range(k - 4, 0, -4))
    e = len(skipped)
    assert e == (0 if k == 1 else ceil(F(k, 4)))
    z = [i for i in range(1, k + 1) if i not in skipped]
    g = [max(h[e + l], rho[z[l]-1]) if l < k - e else h[e + l] for l in range(p - e)]
    U = sum(h)
    ej = [sum(i <= j for i in skipped) for j in range(k + 1)]
    return g, [U] * e, ej, [min(j, e) for j in range(p + 1)]


def matching(h, rho, k):
    """Supply each deficit up to k from the earliest unused surplus."""
    left = {i: h[i] - rho[i] for i in range(k) if h[i] > rho[i]}
    t = {}
    for j in range(k):
        need = rho[j] - h[j]
        for i in sorted(left):
            if need <= 0:
                break
            if i < j and left[i] > 0:
                move = min(need, left[i])
                t[i, j] = move
                left[i] -= move
                need -= move
        assert need <= 0
    return t


def transport_parameters(h, rho, tau):
    """Theorem 5.5. Also returns the cost bounded in Lemma 5.6."""
    p, q = len(h), len(rho)
    k, n = min(p, q), max(p, q)
    H, P = prefix(h, n), prefix(rho, n)
    r = list(rho) + [F(0)] * (n - q)
    U = H[p]
    lam = [F(0)] * (k + 1)
    for (i, j), t in matching(h, rho, k).items():
        lam[i + 1] += t / (h[i] - h[j])
    assert all(x <= 1 for x in lam)
    psi = [H[i] - P[i] + sum(max(h[b] - r[b], 0) for b in range(i, p)) for i in range(p + 1)]
    skipped, start = [], 0
    while start < k - tau:
        b = min(start + tau, k - tau)
        active = [i for i in range(start + 1, b + 1) if rho[i-1] < h[b-1]]
        assert active == list(range(b - len(active) + 1, b + 1))
        number = ceil(sum(lam[i] for i in active))
        skipped += range(b - number + 1, b + 1)
        start = b
    skipped += range(k - tau + 1, k + 1)
    e = len(skipped)
    z = [i for i in range(1, k + 1) if i not in set(skipped)]
    g = [max(h[z[l]+tau-1], rho[z[l]-1]) if l < k - e else h[e + l] for l in range(p - e)]
    y = []
    for i in range(1, e + 1):
        y.append(2 * U if i <= tau else min(2 * U, psi[skipped[i-tau-1]]
                 + tau * (h[i-tau-1] + rho[i-tau-1]) + rho[i-1]))
    kept = {i + tau for i in z} | set(range(k + 1, p + 1))
    ej = [sum(i <= j for i in skipped) for j in range(k + 1)]
    fj = [sum(i not in kept for i in range(1, j + 1)) for j in range(p + 1)]
    return g, y, ej, fj, sum(a * b for a, b in zip(lam, psi))


def conditions(h, rho, g, y, ej, fj):
    """The hypotheses of Lemma 5.1."""
    p, q = len(h), len(rho)
    k, n = min(p, q), p + max(p, q)
    H, P, m, e = prefix(h, n), prefix(rho, n), len(g), len(y)
    G, Y = prefix(g, m), prefix(y, e)
    assert m == p - e and ej[k] == fj[p] == e and ej[0] == fj[0] == 0
    assert all(b - a in (0, 1) for s in (ej, fj) for a, b in zip(s, s[1:]))
    assert all(a >= b for s in (g, y) for a, b in zip(s, s[1:])) and min(g + y, default=0) >= 0
    for V, js, count in ((P, range(k + 1), ej), (H, range(1, p + 1), fj)):
        for j in js:
            i = count[j]
            base = V[j] - G[j-i]
            assert all(base + G[l] <= V[i+l] for l in range(j - i + 1))
            assert all(base + G[l] - Y[i] + Y[c] <= P[c+l] for c in range(i) for l in range(m + 1))
            if V is P:
                assert all(base + G[l] <= H[i+l] for l in range(j - i, m + 1))
    return Y[e] + H[p]


def instance(h, rho, X, g, y, ej, fj):
    """The items of Lemma 5.1, as (value, size), with R and D."""
    p, q = len(h), len(rho)
    k, e, m = min(p, q), len(y), len(g)
    H, P, G, Y = prefix(h, p), prefix(rho, max(p, q)), prefix(g, m), prefix(y, e)
    L, M, big = m + 1, 2 * m + 2, e * (2 * m + 2) + 2 * m + 2
    items = [(v, M) for v in y] + [(v, 1) for v in g] + [(v, big) for v in rho[p:]]
    R = L + 2 * sum(d for _, d in items) + 1
    D = R + L
    for V, js, count, C in ((P, range(k + 1), ej, R), (H, range(1, p + 1), fj, D)):
        for j in js:
            i = count[j]
            items.append((X + V[j] - Y[i] - G[j-i], C - i * M - (j - i)))
    for i in range(1, q - p + 1):
        items.append((X + P[p] - Y[e] - G[m], R - e * M - m - i * big))
    assert all(v >= 0 and d >= 1 for v, d in items)
    return items, R, D


def profile(items, C):
    """Best value by count at capacity C. At most one item is larger than C/2."""
    scale = lcm(*(F(v).denominator for v, _ in items))
    whole = [(int(v * scale), d) for v, d in items if d <= C]
    small = [x for x in whole if 2 * x[1] <= C]
    large = [x for x in whole if 2 * x[1] > C]
    top = min(C, sum(d for _, d in small))
    best = [[0] * (top + 1)]
    for v, d in small:
        best.append([None] * (top + 1))
        for n in range(len(best) - 1, 0, -1):
            old, new = best[n-1], best[n]
            for c in range(top, d - 1, -1):
                if old[c-d] is not None and (new[c] is None or old[c-d] + v > new[c]):
                    new[c] = old[c-d] + v
    out = {}
    for n, row in enumerate(best):
        choices = [(row[top], n)] + [(row[min(C - d, top)], n + 1) for _, d in large]
        gains = [0] + [v for v, _ in large]
        for (x, count), v in zip(choices, gains):
            if x is not None:
                out[count] = max(out.get(count, -1), x + v)
    return [F(out[n], scale) for n in sorted(out)]


def hull(items, C):
    """Increments of the concave hull up to the least count that attains the maximum."""
    f = profile(items, C)
    f = f[:f.index(max(f)) + 1]
    points = []
    for n, v in enumerate(f):
        while len(points) > 1:
            (a, x), (b, y) = points[-2:]
            if (y - x) * (n - b) > (v - y) * (b - a):
                break
            points.pop()
        points.append((n, v))
    out = []
    for (a, x), (b, y) in zip(points, points[1:]):
        out += [(y - x) / (b - a)] * (b - a)
    return out


def realizes(items, R, D, h, rho, X):
    return hull(items, D) == [X] + list(h) and hull(items, R) == [X] + list(rho)


def exact_instance(a, r, b, c, n, X):
    """Theorem 3.3."""
    l = 2 * n + 4
    items = [(X, 2*l + 1)] + [(r, 1)] * 3 + [(c, 2)] * n + [(F(X + 2*a) / 3, l)] * 3
    return items, 2 * l + 4, 3 * l


if __name__ == '__main__':
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--h', nargs='+', type=F, default=[F(v) for v in (20, 17, 15, 10, 8, 5, 4, 2)])
    parser.add_argument('--rho', nargs='+', type=F, default=[F(v) for v in (11, 10, 8, 8, 7, 4, 3)])
    parser.add_argument('--x', type=F)
    args = parser.parse_args()
    h, rho = args.h, args.rho
    assert all(a >= b for s in (h, rho) for a, b in zip(s, s[1:])) and min(h + rho) > 0
    assert dominant(h, rho), 'the pair is not dominant'
    k = min(len(h), len(rho))
    options = [('Theorem 5.2', quarter_parameters(h, rho))]
    options += [(f'Theorem 5.5, tau = {t}', transport_parameters(h, rho, t)[:4]) for t in range(1, k + 1)]
    bound, name, data = min(((conditions(h, rho, *d), s, d) for s, d in options), key=lambda x: x[:2])
    X = bound if args.x is None else args.x
    assert X >= bound, f'the construction needs X >= {bound}'
    items, R, D = instance(h, rho, X, *data)
    assert realizes(items, R, D, h, rho, X)
    print(f'{name}: X = {X}, U = {sum(h)}, R = {R}, D = {D}, both hulls verified')
    print('items (value, size):', ' '.join(f'({v}, {d})' for v, d in items))
