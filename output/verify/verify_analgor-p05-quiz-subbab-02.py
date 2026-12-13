# Verification for P05S02
# Q4: T(n) = T(n-1) + 5, T(1) = 3
def T_dec(n):
    if n == 1:
        return 3
    return T_dec(n - 1) + 5

assert T_dec(20) == 98, f"T_dec(20) expected 98, got {T_dec(20)}"

print("P05S02 verification passed 100%!")
