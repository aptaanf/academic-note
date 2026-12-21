
def test_p02s10():
    # q2: TA = 0.1 * 1024 * 10 = 102.4; TB = 5 * 1024 = 5120; diff = 5017.6
    ta = 0.1 * 1024 * 10
    tb = 5 * 1024
    assert round(tb - ta, 1) == 4096.0
    # q5: 5 / 0.1 = 50
    assert 5 / 0.1 == 50.0
    print("P2S10 verified successfully!")

test_p02s10()
