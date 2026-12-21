
def test_p03s05():
    # q2: for n=1, 3(1) + 5(1) + 12 = 20 <= 20(1)
    assert 3*(1**2) + 5*1 + 12 <= 20*(1**2)
    # q3: 100n == 2n^2 -> n = 50
    assert 100 * 50 == 2 * (50**2) == 5000
    # q4: 4 + 6 + 10 = 20
    assert 4 + 6 + 10 == 20
    print("P3S5 verified successfully!")

test_p03s05()
