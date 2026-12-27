"""Lemma 5.3 for k up to 120, the constant in Lemma 5.6, and Lemma 2.2 on random instances."""
from fractions import Fraction as F
from random import Random
from construct import hull, transport_parameters

windows = 0
for k in range(1, 121):
    skipped = set() if k == 1 else {k - 1} | set(range(k - 4, 0, -4))
    for first in range(1, k + 1):
        for last in range(first, k + 1):
            y = last - first + 1
            f = sum(first <= i <= last for i in skipped)
            g = sum(i > last for i in skipped)
            best = min(y, max(1, (y + g) // 2))
            assert best * (y + g - best) <= (f + g) * y and y * g <= (f + g) * y
            windows += 1
print('windows', windows)

n = 40
h, rho = [F(3)] * n + [F(1, 10**6)] * (2 * n), [F(1)] * (3 * n)
cost = transport_parameters(h, rho, 4)[4]
print('cost over kU in the example of Section 6: %.6f, 4/27 = %.6f' % (cost / (3 * n * sum(h)), F(4, 27)))

rng, done = Random(5), 0
for _ in range(2000):
    items = [(F(rng.randrange(0, 40), 3), rng.randrange(1, 12)) for _ in range(rng.randrange(1, 9))]
    C, step = rng.randrange(1, 40), F(rng.randrange(1, 30), 3)
    new = hull([(max(v - step, F(0)), d) for v, d in items], C) if any(d <= C for _, d in items) else []
    old = hull(items, C) if any(d <= C for _, d in items) else []
    assert new == [v - step for v in old if v > step]
    done += 1
print('changes of value', done)
