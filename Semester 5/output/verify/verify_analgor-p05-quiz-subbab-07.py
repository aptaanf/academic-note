# Verification for P05S07
import math
# Q2: T(n) = 9T(n/3) + n^2
# a=9, b=3 -> log_b a = 2 -> n^2. f(n) = n^2 -> Case 2 -> Theta(n^2 log n)
assert math.log(9, 3) == 2.0

# Q4 & Q5: T(n) = 3T(n/3) + n^1.5
# a=3, b=3 -> log_b a = 1 -> n^1. f(n) = n^1.5 -> Case 3 -> Theta(n^1.5)
# Regularity: a * f(n/b) = 3 * (n/3)^1.5 = 3 / (3 * sqrt(3)) * n^1.5 = (1 / sqrt(3)) * n^1.5
c = 1.0 / math.sqrt(3)
assert c < 1.0, f"Regularity constant expected < 1, got {c}"

print("P05S07 verification passed 100%!")
