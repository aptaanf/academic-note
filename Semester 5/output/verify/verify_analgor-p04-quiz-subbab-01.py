# Verification for P04S01
# Q2: while (i <= n) { if (i == 7) break; i++; }
steps = 0
n = 1_000_000
i = 1
while i <= n:
    steps += 1
    if i == 7:
        break
    i += 1
assert steps == 7, f"Q2 steps expected 7, got {steps}"

# Q4: i = 1; i <= 243; i *= 3
count = 0
i = 1
while i <= 243:
    count += 1
    i *= 3
assert count == 6, f"Q4 count expected 6, got {count}"

print("P04S01 verification passed 100%!")
