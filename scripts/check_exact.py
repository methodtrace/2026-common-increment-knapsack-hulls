"""Theorem 3.3: the construction and the opening example. Proposition 3.4: the instance at X = 3."""
from fractions import Fraction as F
from construct import dominant, exact_instance, realizes

done = 0
for a in range(3, 13):
    for r in range(2, a):
        b = 3 * r - 2 * a
        for c in range(1, b):
            first = -(-2 * (a + r) // c)
            for n in (first, first + 1, first + 4):
                h, rho = [F(v) for v in [a, a, b] + [c] * n], [F(r)] * 3
                X0 = F(3 * n * c, 2) + a
                assert dominant(h, rho)
                for X in (X0, X0 + F(1, 3), 2 * X0):
                    assert realizes(*exact_instance(F(a), F(r), F(b), F(c), n, X), h, rho, X)
                    done += 1
                assert not realizes(*exact_instance(F(a), F(r), F(b), F(c), n, X0 - F(1, 2)), h, rho, X0 - F(1, 2))
print('instances rebuilt', done)
h = [18, 18, 15] + [14] * 5
opening = {X: realizes(*exact_instance(18, 17, 15, 14, 5, X), [F(v) for v in h], [F(17)] * 3, X) for X in (121, 122, 123, 124)}
assert opening == {121: False, 122: False, 123: True, 124: True}
print('opening example: construction rebuilt at X = 121, 122, 123, 124:', *opening.values())
pair = 5 * 14 + 2 * 18
print('U', sum(h), 'least admissible', F(3 * 70, 2) + 18, 'pair bound', pair)
print('three pairs', 3 * pair, 'against', *(f'{2 * (X + 36)} at X = {X};' for X in (121, 122, 123)))
gap = [(F(3), 8)] + [(F(2), 3)] * 3 + [(F(1), 1)] * 2
assert realizes(gap, 8, 17, [F(2)] * 3, [F(1)] * 3, F(3))
print('Proposition 3.4: X = 3 realized with R = 8, D = 17')
