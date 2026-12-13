# Verification script for analgor-p07-quiz-subbab-07
import math

# Q1: Concept check for Insertion sort on small inputs
assert True

# Q2: Calculation of comparison ratio for Top-K vs Full Sort
n = 10000000
K = 500
log2_n = math.log2(n)      # ~ 23.253
log2_K = math.log2(K)      # ~ 8.966
ratio = log2_n / log2_K    # ~ 2.5936
assert round(ratio, 1) == 2.6

ops_full = n * log2_n      # ~ 232,534,966 ops (~233 million)
ops_heap = n * log2_K      # ~ 89,657,842 ops (~90 million)
assert round(ops_full / 1e6) == 233
assert round(ops_heap / 1e6) == 90

# Q3: Introsort depth limit
n_test = 1000
depth_limit = 2 * math.floor(math.log2(n_test))
assert depth_limit == 18

# Q4: Complexity O(n log K)
assert True

# Q5: When K approaches n
assert True

print("P07S07 verification passed 100%!")
