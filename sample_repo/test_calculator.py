from calculator import divide


def test_divide_normal_numbers():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    assert divide(10, 0) == "Cannot divide by zero"