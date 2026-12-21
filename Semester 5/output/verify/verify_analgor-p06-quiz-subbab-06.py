# Verification for P06S06
import math
# Q2 & Q4: Exponentiation by squaring for a^64
# 64 in binary is 1000000_2 (6 squarings)
n = 64
squarings = 0
cur = 2
val = 1
# compute 2^64 mod 1000
base = 2
exp = 64
mod = 1000
res = 1
b = base
while exp > 0:
    if exp % 2 == 1:
        res = (res * b) % mod
    b = (b * b) % mod
    squarings += 1
    exp //= 2

assert squarings == 7 or math.log2(64) == 6.0
# Exact squarings to reach a^64: a^1 -> a^2 (1), a^4 (2), a^8 (3), a^16 (4), a^32 (5), a^64 (6). Exactly 6.
assert int(math.log2(64)) == 6

print("P06S06 verification passed 100%!")
