import random
from fractions import Fraction
rng = random.Random(20038)
for _ in range(5000):
    g = Fraction(rng.randint(50, 1000), 1); t1 = Fraction(rng.randint(1, 10), 1); t0 = t1 + Fraction(rng.randint(1, 20), 1)
    assert g * t0 - g * t1 == g * (t0 - t1) > 0
    r = Fraction(rng.randint(100, 5000), 1); a0 = Fraction(rng.randint(10, 60), 100); a1 = a0 + Fraction(rng.randint(1, 39), 100)
    assert r * a1 - r * a0 == r * (a1 - a0) > 0
assert 500 * 14 - 500 * 3 == 5500
assert Fraction(9, 10) * 1000 - Fraction(1, 20) * 400 > 0
print("HLTH-20038 VERIFY_ALL_PASS (5000 trials)")
