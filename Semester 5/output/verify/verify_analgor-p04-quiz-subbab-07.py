# Verification for P04S07
# Q2: repeated squaring steps for n = 65536
n = 65536
steps = 0
i = 2
while i < n:
    steps += 1
    i = i * i
# i: 2 (step 1, i->4), 4 (step 2, i->16), 16 (step 3, i->256), 256 (step 4, i->65536)
# log2(log2(65536)) = log2(16) = 4
assert steps == 4, f"Q2 steps expected 4, got {steps}"

# Q4: i = 1; i < 1024; i *= 4
n = 1024
iter_count = 0
i = 1
while i < n:
    iter_count += 1
    i *= 4
assert iter_count == 5, f"Q4 iter expected 5, got {iter_count}"

print("P04S07 verification passed 100%!")
