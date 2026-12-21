
import math
def test_p01s08():
    # q2: 3*8 - 5 == 8 + 11 == 19
    assert 3*8 - 5 == 8 + 11 == 19
    # q4: C(7, 3) = 35
    assert math.comb(7, 3) == 35
    # q5: n=7 -> 7^2 - 6*7 + 5 = 49 - 42 + 5 = 12; 2*7 - 2 = 12
    assert 7**2 - 6*7 + 5 == 2*7 - 2 == 12
    print("P1S8 verified successfully!")

test_p01s08()
