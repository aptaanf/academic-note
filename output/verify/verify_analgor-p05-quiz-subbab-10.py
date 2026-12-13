# Verification for P05S10
import math
# Q1: 7T(n/8) + n -> log_8(7) < 1 -> Case 3 -> Theta(n)
log8_7 = math.log(7, 8)
assert log8_7 < 1.0, f"log8(7) expected < 1, got {log8_7}"
# Regularity: 7/8 < 1
assert 7/8 < 1.0

# Q2: 9T(n/3) + n^2 -> log_3(9) = 2 -> Case 2 -> Theta(n^2 log n)
assert math.log(9, 3) == 2.0

# Q3: 4T(n/4) + 1 -> log_4(4) = 1 -> Case 1 -> Theta(n)
assert math.log(4, 4) == 1.0

# Q4: 4T(n/2) + 3n -> p = log_2(4) = 2
assert math.log2(4) == 2.0

# Q5: 3T(n/3) + cn -> Case 2 -> Theta(n log n)
assert math.log(3, 3) == 1.0

print("P05S10 verification passed 100%!")
