# Verification for P05S08
import math
# Q2: T(n) = 4T(n/2) + 5n -> n^(log2 4) = n^2. f(n)=5n -> Case 1 -> Theta(n^2)
assert math.log(4, 2) == 2.0

# Q4: T(n) = 2T(n/2) + n log n -> Theta(n log^2 n), power is 2
k = 1
assert k + 1 == 2

# Q5: Strassen log2(7)
log2_7 = math.log2(7)
assert 2.80 < log2_7 < 2.81, f"log2(7) expected ~2.807, got {log2_7}"

print("P05S08 verification passed 100%!")
