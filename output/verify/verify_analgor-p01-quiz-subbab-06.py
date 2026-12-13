
def test_p01s06():
    # q2: sum(2**i for i in range(5)) = 31
    assert sum(2**i for i in range(5)) == 31
    # q4: sum(3**i for i in range(4)) = 1 + 3 + 9 + 27 = 40
    assert sum(3**i for i in range(4)) == 40
    # q5: 2**9 = 512
    assert 2**9 == 512
    print("P1S6 verified successfully!")

test_p01s06()
