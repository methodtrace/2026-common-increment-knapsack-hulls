"""The hypotheses of Lemma 5.1 for the choices of Theorems 5.2 and 5.5, and the cost in Lemma 5.6."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from random import Random
from construct import conditions, quarter_parameters, transport_parameters
from pairs import random_pair

rng, count = Random(20261226), Counter()
for _ in range(2400):
    h, rho = random_pair(rng, 32)
    p, k, U = len(h), min(len(h), len(rho)), sum(h)
    cost_bound = U * max(F(4*k, 27), F(k * (p - k), 4 * p))
    taus = {rng.randint(1, k), min(k, isqrt(k) // 2 + 1)}
    data = [(quarter_parameters(h, rho), None)] + [(transport_parameters(h, rho, t), t) for t in sorted(taus)]
    for d, tau in data:
        need = conditions(h, rho, *d[:4])
        if tau is None:
            assert need == (len(d[1]) + 1) * U
            count['conditions, Theorem 5.2'] += 1
        else:
            assert d[4] <= cost_bound
            assert need <= cost_bound + (4 * tau + -((tau - k) // tau) + 2) * U
            count['conditions, Theorem 5.5'] += 1
for key in sorted(count):
    print(key, count[key])
