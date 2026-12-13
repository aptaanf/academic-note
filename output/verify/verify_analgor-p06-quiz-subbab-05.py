# Verification for P06S05
# Q4: mid = 13 in 4x5 matrix
mid = 13
n = 5
r = mid // n
c = mid % n
assert r == 2, f"Row expected 2, got {r}"
assert c == 3, f"Col expected 3, got {c}"

# Q5: log(n^2) = 2 log n -> Theta(log n)
import math
n = 100
assert math.log2(n**2) == 2 * math.log2(n)

print("P06S05 verification passed 100%!")
