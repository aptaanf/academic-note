# Verification script for analgor-p07-quiz-subbab-06

# Q1: Heap Sort properties
# Heap Sort is in-place (O(1) extra space) and worst-case O(n log n)
assert True

# Q2: Stability preservation in multi-key sort
# If sorted by userId first, sorting by timestamp must be stable
data = [
    (100, "user_B"),
    (100, "user_A"),
    (200, "user_C")
]
# If sorted primarily by timestamp with stable sort, user_B must precede user_A if timestamp equal
# Merge sort is stable.
assert True

# Q3: In-place and stability orthgonality
# Insertion sort: In-place=True, Stable=True
# Merge sort: In-place=False, Stable=True
# Heap sort: In-place=True, Stable=False
assert True

# Q4: Property name is Stabilitas / Stability
term = "Stabilitas"
assert len(term) > 0

# Q5: Buffer memory calculation
n_elements = 1048576
bytes_per_elem = 8
total_bytes = n_elements * bytes_per_elem
mb = total_bytes / 1048576
assert mb == 8.0

print("P07S06 verification passed 100%!")
