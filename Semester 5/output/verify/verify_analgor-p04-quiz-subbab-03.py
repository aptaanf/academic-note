# Verification for P04S03
# Q2: 6n step 3 -> 2n
n = 50
steps = sum(1 for i in range(0, 6*n, 3))
assert steps == 2*n, f"Q2 steps expected {2*n}, got {steps}"

# Q4: 4n step 4 for n=45 -> 45
n = 45
steps = sum(1 for i in range(0, 4*n, 4))
assert steps == 45, f"Q4 steps expected 45, got {steps}"

print("P04S03 verification passed 100%!")
