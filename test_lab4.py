from algolab.gcd import gcd_iterative, gcd_recursive
from algolab.sorts import insertion_sort, merge_sort
from algolab.stack import Stack
from algolab.generators import (
    random_list,
    sorted_list,
    reverse_list,
    almost_sorted_list,
    duplicates_list
)


def test_gcd():
    assert gcd_iterative(48, 18) == 6
    assert gcd_recursive(48, 18) == 6
    assert gcd_iterative(10, 0) == 10
    assert gcd_recursive(0, 15) == 15
    assert gcd_iterative(-12, 8) == 4
    assert gcd_recursive(7, 3) == 1


def test_sorts():
    for sort in [insertion_sort, merge_sort]:
        assert sort([]) == []
        assert sort([5]) == [5]
        assert sort([1, 2, 3]) == [1, 2, 3]
        assert sort([3, 2, 1]) == [1, 2, 3]
        assert sort([3, 1, 3]) == [1, 3, 3]
        assert sort([-2, 5, -7]) == [-7, -2, 5]

        numbers = [3, 1, 2]
        assert sort(numbers) == [1, 2, 3]
        assert numbers == [3, 1, 2]


def test_stack():
    stack = Stack()

    assert len(stack) == 0
    assert not stack

    stack.push(10)
    stack.push(20)

    assert len(stack) == 2
    assert bool(stack)
    assert stack.peek() == 20
    assert len(stack) == 2

    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0

    try:
        stack.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалась ошибка пустого стека")

    try:
        stack.peek()
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалась ошибка пустого стека")


def test_generators():
    assert len(random_list(10)) == 10
    assert random_list(10, 42) == random_list(10, 42)
    assert sorted_list(5) == [0, 1, 2, 3, 4]
    assert reverse_list(5) == [4, 3, 2, 1, 0]
    assert len(almost_sorted_list(10)) == 10
    assert almost_sorted_list(0) == []
    assert len(duplicates_list(20)) == 20
    assert len(set(duplicates_list(20))) <= 6


test_gcd()
test_sorts()
test_stack()
test_generators()

print("Все тесты пройдены")