from algolab.gcd import gcd_iterative, gcd_recursive


def test_gcd():
    assert gcd_iterative(48, 18) == 6
    assert gcd_recursive(48, 18) == 6
    assert gcd_iterative(10, 0) == 10
    assert gcd_recursive(0, 15) == 15
    assert gcd_iterative(-12, 8) == 4
    assert gcd_recursive(7, 3) == 1


test_gcd()
print("Тесты НОД пройдены")