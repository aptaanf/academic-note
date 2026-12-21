import sys
sys.stdout.reconfigure(encoding='utf-8')

print("=== VERIFYING P02S06 (Analisis Kasus Masukan) ===")

# Q2: Average case cost with condition probability p = 0.4
# Base cost: f_base = 2.5*n + 3.5
# Inside IF cost = 1.5
# With p = 0.4: additional cost per element = 0.4 * 1.5 = 0.6
# Total f(n) = (2.5 + 0.6)*n + 3.5 = 3.1*n + 3.5
n = 100
p = 0.4
f_best = 2.5 * n + 3.5
f_worst = 4.0 * n + 3.5
f_avg = 3.1 * n + 3.5

print(f"For n = {n}:")
print(f"f_best = {f_best}")
print(f"f_avg (p=0.4) = {f_avg}")
print(f"f_worst = {f_worst}")
assert f_best < f_avg < f_worst, "Average case must be between best and worst"

# Q4: Difference f_worst - f_best for n = 120
# f_worst(n) = 4*n + 3.5
# f_best(n) = 2.5*n + 3.5
# Diff = (4 - 2.5)*n = 1.5*n
diff = 1.5 * 120
print(f"Diff for n=120: {diff}")
assert diff == 180.0, "Diff must be 180"

print("P02S06 VERIFICATION PASSED!\n")
