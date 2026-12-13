# Verification for P07S02
# Q2: A = [9, 5, 6, 3, 3, 8, 1] after 2 iterations of Insertion Sort
A = [9, 5, 6, 3, 3, 8, 1]
# Iteration 1 (i=1, key=5)
key = A[1]
j = 0
while j >= 0 and A[j] > key:
    A[j + 1] = A[j]
    j -= 1
A[j + 1] = key
assert A == [5, 9, 6, 3, 3, 8, 1]

# Iteration 2 (i=2, key=6)
key = A[2]
j = 1
while j >= 0 and A[j] > key:
    A[j + 1] = A[j]
    j -= 1
A[j + 1] = key
assert A == [5, 6, 9, 3, 3, 8, 1], f"Mismatch after iter 2: {A}"

# Q4: comparisons for [8, 4, 2, 1]
A_rev = [8, 4, 2, 1]
comps = 0
for i in range(1, len(A_rev)):
    key = A_rev[i]
    j = i - 1
    while j >= 0:
        comps += 1
        if A_rev[j] > key:
            A_rev[j + 1] = A_rev[j]
            j -= 1
        else:
            break
    A_rev[j + 1] = key
assert comps == 6, f"Comps expected 6, got {comps}"

print("P07S02 verification passed 100%!")
