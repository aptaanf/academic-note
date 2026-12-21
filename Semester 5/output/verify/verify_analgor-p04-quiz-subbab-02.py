# Verification for P04S02
import math
# Q2: prime test best vs worst
def is_prime(n):
    steps = 0
    for i in range(2, int(math.isqrt(n)) + 1):
        steps += 1
        if n % i == 0:
            return False, steps
    return True, steps

# Best case n=100 (even)
_, steps_best = is_prime(100)
assert steps_best == 1, f"Best case expected 1, got {steps_best}"

# Worst case n=101 (prime, isqrt(101) = 10)
_, steps_worst = is_prime(101)
assert steps_worst == 9, f"Worst case expected 9 (from 2 to 10), got {steps_worst}"

# Q4: count steps for n = 10000
count = 0
n = 10000
for i in range(1, int(math.isqrt(n)) + 1):
    count += 1
assert count == 100, f"Q4 count expected 100, got {count}"

print("P04S02 verification passed 100%!")
