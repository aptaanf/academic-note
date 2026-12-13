# Verification for P05S09
# Q3: Regularity check for T(n) = T(n/2) + 2^n
# a * f(n/b) = 1 * 2^(n/2)
# c * f(n) = c * 2^n
# ratio = 2^(n/2) / 2^n = 2^(-n/2)
# For n = 10, ratio = 2^(-5) = 1/32 < 1. Regularity holds!
import math
n = 10
ratio = (2**(n/2)) / (2**n)
assert ratio < 0.5, f"Regularity ratio mismatch: {ratio}"

print("P05S09 verification passed 100%!")
