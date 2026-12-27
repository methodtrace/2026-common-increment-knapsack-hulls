"""Random dominant pairs for the checks. Most of them have an equal partial sum."""
from fractions import Fraction as F
from construct import dominant, prefix


def random_pair(rng, longest):
    p, q = rng.randint(1, longest), rng.randint(1, longest)
    kind, top = rng.randrange(4), rng.choice((3, 6, 30))
    if kind < 2:
        h = [F(rng.randint(1, top), rng.choice((1, 1, 2))) for _ in range(p)]
    else:
        a = rng.randint(1, p)
        h = [F(top)] * a + [F(rng.randint(1, 3), rng.randint(1, 9))] * (p - a)
    shape = rng.randrange(3)
    if shape == 0:
        rho = [F(1)] * q
    elif shape == 1:
        rho = [F(rng.randint(1, top)) for _ in range(q)]
    else:
        b = rng.randint(1, q)
        rho = [F(rng.randint(2, 9))] * b + [F(1, rng.randint(1, 30))] * (q - b)
    h.sort(reverse=True)
    rho.sort(reverse=True)
    n = max(p, q)
    factor = min(x / y for x, y in zip(prefix(h, n)[1:], prefix(rho, n)[1:]))
    if rng.randrange(5) == 0:
        factor *= F(rng.randint(1, 19), 20)
    rho = [v * factor for v in rho]
    assert dominant(h, rho)
    return h, rho
