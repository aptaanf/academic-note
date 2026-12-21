# Verification for P05S05
# Q4: -2d + 1 <= -d <=> d >= 1
d_min = 1
assert -2 * d_min + 1 <= -d_min, "Pertidaksamaan d=1 gagal"

# Check induction for T(n) = 2T(n/2) + 1, T(1) = 1
# T(1) = 1
# T(2) = 3
# T(4) = 7
# T(8) = 15
# T(n) = 2n - 1. If we guess cn - d with c=2, d=1: cn - d = 2n - 1 exact match!
def T_exact(n):
    if n == 1:
        return 1
    return 2 * T_exact(n // 2) + 1

for k in range(1, 6):
    n = 2**k
    assert T_exact(n) == 2*n - 1, f"Mismatch at n={n}"

print("P05S05 verification passed 100%!")
