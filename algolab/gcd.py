def gcd_iterative(a, b):
    if type(a) is not int or type(b) is not int:
        raise TypeError("Ожидались целые числа")

    a = abs(a)
    b = abs(b)

    while b != 0:
        r = a % b
        a = b
        b = r

    return a


def gcd_recursive(a, b):
    if type(a) is not int or type(b) is not int:
        raise TypeError("Ожидались целые числа")

    if b == 0:
        return abs(a)

    return gcd_recursive(b, a % b)
