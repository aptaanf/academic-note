# Verification for P04S06
# Q2: 2n * 3m = 6nm
n, m = 10, 15
steps = 0
for i in range(2*n):
    for j in range(3*m):
        steps += 1
assert steps == 6 * n * m, f"Q2 steps expected {6*n*m}, got {steps}"

# Q4: ops for n=50, m=80
ops = 0
for i in range(1, 51):
    for j in range(1, 81):
        ops += 2
assert ops == 8000, f"Q4 ops expected 8000, got {ops}"

# Q5: n log m
n, m = 10, 64
steps_log = 0
for i in range(n):
    j = 1
    while j <= m:
        steps_log += 1
        j *= 2
# j takes values 1, 2, 4, 8, 16, 32, 64 -> 7 steps per outer iteration. Total 70.
assert steps_log == n * 7, f"Q5 steps expected {n*7}, got {steps_log}"

print("P04S06 verification passed 100%!")
