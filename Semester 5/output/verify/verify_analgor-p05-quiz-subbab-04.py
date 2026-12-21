# Verification for P05S04
# Q2: T(n) = 4T(n/2) + n -> level j cost is 4^j * (n / 2^j) = 2^j * n
n = 64
c0 = n
c1 = 4 * (n // 2) # 2n
assert c1 == 2 * n, f"Level 1 mismatch: {c1} vs {2*n}"

# Q4: T(n) = 2T(n/4) + n, for n=64, level 1 cost = 2 * (64 / 4) = 32
cost_lvl1 = 2 * (64 // 4)
assert cost_lvl1 == 32, f"Q4 cost expected 32, got {cost_lvl1}"

# Q5: leaves = 8^(log2 n) = n^3
import math
n = 16
leaves = 8 ** int(math.log2(n))
assert leaves == n**3, f"Q5 leaves expected {n**3}, got {leaves}"

print("P05S04 verification passed 100%!")
