# Verification for P06S03
# Q4: Doubling steps to exceed index 35
target_idx = 35
idx = 1
doublings = 0
while idx < target_idx:
    idx *= 2
    doublings += 1
assert doublings == 6, f"Doublings expected 6, got {doublings}"
assert idx == 64

print("P06S03 verification passed 100%!")
