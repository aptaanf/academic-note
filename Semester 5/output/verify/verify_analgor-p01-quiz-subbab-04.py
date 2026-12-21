
import math
def test_p01s04():
    # q2: C(8, 3) = 8*7*6 / 6 = 56
    assert math.comb(8, 3) == 56
    # q4: C(6, 2) = 6*5 / 2 = 15
    assert math.comb(6, 2) == 15
    print("P1S4 verified successfully!")

test_p01s04()
