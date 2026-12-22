import random


def random_list(n, seed=42):
    rng = random.Random(seed)
    numbers = []

    for i in range(n):
        numbers.append(rng.randint(-10000, 10000))

    return numbers


def sorted_list(n):
    return list(range(n))


def reverse_list(n):
    return list(range(n - 1, -1, -1))


def almost_sorted_list(n, seed=42):
    rng = random.Random(seed)
    numbers = list(range(n))

    if n < 2:
        return numbers

    for i in range(max(1, n // 20)):
        a = rng.randint(0, n - 2)
        numbers[a], numbers[a + 1] = numbers[a + 1], numbers[a]

    return numbers


def duplicates_list(n, seed=42):
    rng = random.Random(seed)
    numbers = []

    for i in range(n):
        numbers.append(rng.randint(0, 5))

    return numbers
