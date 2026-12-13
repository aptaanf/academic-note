# Verification for P05S01
# Q4: T(n) = 2T(n/2) + 2n, T(1) = 2
def T(n):
    if n == 1:
        return 2
    return 2 * T(n // 2) + 2 * n

assert T(1) == 2
assert T(2) == 8
assert T(4) == 24, f"T(4) expected 24, got {T(4)}"

print("P05S01 verification passed 100%!")
