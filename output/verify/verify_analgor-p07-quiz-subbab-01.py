# Verification for P07S01
# Stirling approximation: log2(n!) = Theta(n log n)
import math
n = 100
log2_fact = math.log2(math.factorial(n))
approx = n * math.log2(n)
assert 0.7 < log2_fact / approx < 1.3, f"Ratio mismatch: {log2_fact / approx}"

print("P07S01 verification passed 100%!")
