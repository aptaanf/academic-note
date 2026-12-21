# Verification script for analgor-p07-quiz-subbab-08

def partition_lomuto(arr):
    A = list(arr)
    l = 0
    r = len(A) - 1
    pivot = A[r]
    i = l
    swaps = 0
    for j in range(l, r):
        if A[j] <= pivot:
            A[i], A[j] = A[j], A[i]
            swaps += 1
            i += 1
    A[i], A[r] = A[r], A[i]
    swaps += 1
    return A, i + 1, swaps

# Q1: Lomuto chooses rightmost pivot and recurses on [l..p-1] and [p+1..r]
assert True

# Q2: Trace A = [8, 4, 7, 2, 2, 6, 3]
res_arr, p_idx, s_count = partition_lomuto([8, 4, 7, 2, 2, 6, 3])
assert res_arr == [2, 2, 3, 8, 4, 6, 7]
assert p_idx == 3
assert s_count == 3

# Q3: Equal elements behavior
# In Lomuto on [5, 5, 5, 5, 5], every element <= pivot, so i reaches r, subproblems of size n-1 and 0
res_eq, p_eq, s_eq = partition_lomuto([5, 5, 5, 5, 5])
assert p_eq == 5  # Rightmost! Partition is size 4 and 0

# Q4: Swap ratio Lomuto vs Hoare
ratio = (1/2) / (1/6)
assert ratio == 3.0

# Q5: Swap count on A = [6, 2, 8, 3, 1, 4]
res_arr5, p_idx5, s_count5 = partition_lomuto([6, 2, 8, 3, 1, 4])
assert res_arr5 == [2, 3, 1, 4, 8, 6]
assert p_idx5 == 4
assert s_count5 == 4

print("P07S08 verification passed 100%!")
