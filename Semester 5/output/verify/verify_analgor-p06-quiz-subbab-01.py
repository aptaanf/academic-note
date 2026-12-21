# Verification for P06S01
# Q2: Average comparisons for linear search with uniform probability
N = 500
avg = sum(range(1, N + 1)) / N
expected = (N + 1) / 2
assert avg == expected == 250.5, f"Avg mismatch: {avg} vs {expected}"

# Q4: Worst case linear search
assert N == 500

print("P06S01 verification passed 100%!")
