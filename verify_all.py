import random
from fractions import Fraction
rng = random.Random(20059)
for _ in range(5000):
    E = Fraction(rng.randint(100, 5000), 1); c0 = Fraction(rng.randint(10, 50), 100); c1 = c0 + Fraction(rng.randint(1, 49), 100)
    assert E * (1 - c0) - E * (1 - c1) == E * (c1 - c0) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 250), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(12000, 60) - Fraction(12000, 200) == 140
print("HLTH-20059 VERIFY_ALL_PASS (5000 trials)")
