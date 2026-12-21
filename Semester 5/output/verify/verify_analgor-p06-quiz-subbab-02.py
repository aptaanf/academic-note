# Verification for P06S02
# Q2: A = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], x = 80
A = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
low, high = 0, 9
x = 80
pos = low + int(((x - A[low]) / (A[high] - A[low])) * (high - low))
assert pos == 7, f"Q2 pos expected 7, got {pos}"
assert A[pos] == 80

# Q5: A = [0, 100, 200, 300, 400], x = 300
A5 = [0, 100, 200, 300, 400]
low5, high5 = 0, 4
x5 = 300
pos5 = low5 + int(((x5 - A5[low5]) / (A5[high5] - A5[low5])) * (high5 - low5))
assert pos5 == 3, f"Q5 pos expected 3, got {pos5}"
assert A5[pos5] == 300

print("P06S02 verification passed 100%!")
