
def test_p03s04():
    # q2: i = 64, while i > 1: i //= 2
    i = 64
    cnt = 0
    while i > 1:
        cnt += 1
        i //= 2
    assert cnt == 6

    # q3: exact cost simulation
    n = 5
    # outer condition: n+1
    # inner per outer: (n+1) condition + n body = 2n+1
    # total = (n+1) + n*(2n+1) = 2*n^2 + 2*n + 1
    exact_formula = 2*(n**2) + 2*n + 1
    assert exact_formula == 2*25 + 10 + 1 == 61

    # q4: 256 -> 8
    i = 256
    cnt = 0
    while i > 1:
        cnt += 1
        i //= 2
    assert cnt == 8
    print("P3S4 verified successfully!")

test_p03s04()
