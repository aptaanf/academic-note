
def test_p01s02():
    # q2: sum(3**i for i in range(3)) = 1 + 3 + 9 = 13
    assert sum(3**i for i in range(3)) == 13
    # q4: 2**5 = 32
    assert 2**5 == 32
    print("P1S2 verified successfully!")

test_p01s02()
