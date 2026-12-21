
def test_p01s03():
    # q2: n^2 - 3n == 5n + 20 for n=10
    n = 10
    assert n**2 - 3*n == 5*n + 20 == 70
    # q4: 6n + 10 == n^2 - 2n - 10 for n=10
    assert 6*n + 10 == n**2 - 2*n - 10 == 70
    print("P1S3 verified successfully!")

test_p01s03()
