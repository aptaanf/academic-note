# Verification for P05S03
# Q2: T(n) = 3T(n/3) + n, T(1) = 1
import math
def T_tri(n):
    if n == 1:
        return 1
    return 3 * T_tri(n // 3) + n

for k in range(1, 5):
    n = 3**k
    expected = n * k + n
    actual = T_tri(n)
    assert actual == expected, f"Q2 mismatch for n={n}: {actual} vs {expected}"

# Q4: T(n) = T(n-1) + 2n, T(0) = 0
def T_sq(n):
    if n == 0:
        return 0
    return T_sq(n - 1) + 2 * n

assert T_sq(10) == 110, f"Q4 expected 110, got {T_sq(10)}"

print("P05S03 verification passed 100%!")
