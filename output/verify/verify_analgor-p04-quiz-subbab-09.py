# Verification for P04S09
# Q1: n/4 to n inclusive
n = 100
steps = len(range(n // 4, n + 1))
expected = (3 * n) // 4 + 1
assert steps == expected, f"Q1 mismatch: {steps} vs {expected}"

# Q3: while i < n with n = n // 2
import math
n = 1024
i = 0
steps_while = 0
while i < n:
    n = n // 2
    i += 1
    steps_while += 1
# 1024: (i=0, n->512), (i=1, n->256), (i=2, n->128), (i=3, n->64), (i=4, n->32), (i=5, n->16), (i=6, n->8), (i=7, n->4) -> stops at step 8
assert steps_while == 8, f"Q3 steps expected 8, got {steps_while}"

# Q4: bubble sort comparisons for n=20
n = 20
comps = 0
for i in range(n - 1):
    for j in range(n - 1 - i):
        comps += 1
assert comps == 190, f"Q4 comps expected 190, got {comps}"

print("P04S09 verification passed 100%!")
