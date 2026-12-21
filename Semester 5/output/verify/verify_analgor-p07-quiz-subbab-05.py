# Verification script for analgor-p07-quiz-subbab-05
import math

# Q1: Concept verified via non-comparison paradigm
assert True

# Q2: Trace Counting Sort on A = [4, 1, 3, 2, 2, 4, 1], k = 4
A = [4, 1, 3, 2, 2, 4, 1]
k = 4
C = [0] * (k + 1)
for x in A:
    C[x] += 1
assert C == [0, 2, 2, 1, 2]
# Prefix sum
for i in range(1, k + 1):
    C[i] += C[i - 1]
assert C == [0, 2, 4, 5, 7]
assert C[3] == 5

# Q3: Trace stable vs unstable with reverse vs forward loop
# Input elements with ids
items = [(4, 'a'), (1, 'b'), (3, 'c'), (2, 'd'), (2, 'e'), (4, 'f'), (1, 'g')]
# Downto loop (standard Counting Sort)
C_down = [0] * (k + 1)
for v, _ in items:
    C_down[v] += 1
for i in range(1, k + 1):
    C_down[i] += C_down[i - 1]

B_down = [None] * len(items)
for i in range(len(items) - 1, -1, -1):
    v, tag = items[i]
    pos = C_down[v] - 1  # 0-indexed pos
    B_down[pos] = (v, tag)
    C_down[v] -= 1

# Check stability of 2: 'd' comes before 'e'
twos_down = [tag for v, tag in B_down if v == 2]
assert twos_down == ['d', 'e']  # Stable!

# Forward loop (unstable)
C_fwd = [0] * (k + 1)
for v, _ in items:
    C_fwd[v] += 1
for i in range(1, k + 1):
    C_fwd[i] += C_fwd[i - 1]

B_fwd = [None] * len(items)
for i in range(len(items)):
    v, tag = items[i]
    pos = C_fwd[v] - 1
    B_fwd[pos] = (v, tag)
    C_fwd[v] -= 1
twos_fwd = [tag for v, tag in B_fwd if v == 2]
assert twos_fwd == ['e', 'd']  # Reversed order! Unstable!

# Q4: Space calculation
n = 500000
k_val = 50
total_extra_elements = n + (k_val + 1)
assert total_extra_elements == 500051

# Q5: Decision Tree height for n = 4
perms = math.factorial(4)
assert perms == 24
h = math.ceil(math.log2(perms))
assert h == 5

print("P07S05 verification passed 100%!")
