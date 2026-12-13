
def test_p03s08():
    # q2: 2**(n+1) == 2 * 2**n
    for n in [1, 5, 10]:
        assert 2**(n+1) == 2 * (2**n)
    # q4: 2**3 = 8
    assert 2**3 == 8
    print("P3S8 verified successfully!")

test_p03s08()
