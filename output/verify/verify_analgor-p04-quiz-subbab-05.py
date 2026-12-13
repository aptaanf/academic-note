# Verification for P04S5
# Q2: sum for i=1..n, j=1..i
n = 20
total = sum(i for i in range(1, n + 1))
formula = n * (n + 1) // 2
assert total == formula, f"Q2 formula mismatch: {total} vs {formula}"

# Q4: for i=1..15, j=i..15
n = 15
count = 0
for i in range(1, n + 1):
    for j in range(i, n + 1):
        count += 1
assert count == 120, f"Q4 count expected 120, got {count}"

# Q5: sum of squares
n = 10
total_sq = sum(i**2 for i in range(1, n + 1))
formula_sq = n * (n + 1) * (2*n + 1) // 6
assert total_sq == formula_sq, f"Q5 formula mismatch: {total_sq} vs {formula_sq}"

print("P04S05 verification passed 100%!")
