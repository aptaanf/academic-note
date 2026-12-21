import sys
sys.stdout.reconfigure(encoding='utf-8')

print("=== VERIFYING P04S04 (ADD vs MULTIPLY Principle) ===")

# Q2: Outer loop runs n times. Inside, loop 1 runs 3n times, loop 2 runs 2n times sequentially.
# Total operations T(n) = n * (3n + 2n) = 5n^2
def sim_q2(n):
    count = 0
    for i in range(n):
        for j in range(3 * n):
            count += 1
        for k in range(2 * n):
            count += 1
    return count

for test_n in [5, 10, 20]:
    expected = 5 * test_n**2
    actual = sim_q2(test_n)
    print(f"n={test_n}: expected={expected}, actual={actual}")
    assert actual == expected

# Q3: Outer loop runs n times, inner while(c < i) where c is NOT reset!
def sim_q3(n):
    c = 0
    count = 0
    for i in range(n):
        while c < i:
            count += 1
            c += 1
    return count

# For n = 10:
# i=0: c=0, c<0 False
# i=1: c=0, c<1 True (c becomes 1, count=1)
# i=2: c=1, c<2 True (c becomes 2, count=2)
# ...
# i=n-1: c=n-2, c<n-1 True (c becomes n-1, count=n-1)
# Total count = n - 1 = Theta(n)
for test_n in [5, 10, 50, 100]:
    actual = sim_q3(test_n)
    print(f"Unreset while loop for n={test_n}: count={actual} (which is {test_n-1})")
    assert actual == test_n - 1

# Q4: Outer loop n=50. Inside, three sequential loops with 4, 2n, and 3n operations.
# T(n) = n * (4 + 2n + 3n) = n * (4 + 5n)
def sim_q4(n):
    total = 0
    for i in range(n):
        total += 4
        total += 2 * n
        total += 3 * n
    return total

expected_q4 = 50 * (4 + 5 * 50) # 50 * 254 = 12700
actual_q4 = sim_q4(50)
print(f"Q4 for n=50: expected={expected_q4}, actual={actual_q4}")
assert actual_q4 == 12700

print("P04S04 VERIFICATION PASSED!\n")
