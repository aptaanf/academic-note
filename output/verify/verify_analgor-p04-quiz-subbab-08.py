# Verification for P04S08
# Q3: while loop unreset trap
n = 100
c = 0
sum_val = 0
c_inc = 0
for i in range(n):
    while c < n:
        sum_val += c
        c += 1
        c_inc += 1
assert c_inc == n, f"Q3 c_inc expected {n}, got {c_inc}"

# Q4: total for n = 10
n = 10
total = 0
for i in range(3*n):
    total += 1
for i in range(n):
    for j in range(2*n):
        total += 1
assert total == 230, f"Q4 total expected 230, got {total}"

print("P04S08 verification passed 100%!")
