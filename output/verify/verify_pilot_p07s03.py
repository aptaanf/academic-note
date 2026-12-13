import sys
sys.stdout.reconfigure(encoding='utf-8')

print("=== VERIFYING P07S03 (Merge Sort) ===")

# Q2: Merge two sorted sub-arrays: Left = [3, 7, 12, 15] and Right = [2, 7, 9, 20]
def count_merge_comparisons(left, right):
    i = 0
    j = 0
    comps = 0
    merged = []
    while i < len(left) and j < len(right):
        comps += 1
        # stable comparison: left[i] <= right[j]
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return comps, merged

left = [3, 7, 12, 15]
right = [2, 7, 9, 20]
comps, merged = count_merge_comparisons(left, right)
print(f"Merged result: {merged}")
print(f"Total element comparisons: {comps}")
assert merged == sorted(left + right)
assert comps == 7, "Total comparisons must be 7"

# Q4: Recursion tree levels from n = 1024 down to 1:
import math
levels = int(math.log2(1024))
print(f"log2(1024) levels: {levels}")
assert levels == 10

print("P07S03 VERIFICATION PASSED!\n")
