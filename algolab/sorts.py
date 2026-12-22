def insertion_sort(numbers, key=lambda x: x):
    arr = numbers.copy()

    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1

        while j >= 0 and key(arr[j]) > key(current):
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = current

    return arr


def merge_sort(numbers, key=lambda x: x):
    if len(numbers) <= 1:
        return numbers.copy()

    mid = len(numbers) // 2

    left = merge_sort(numbers[:mid], key=key)
    right = merge_sort(numbers[mid:], key=key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
