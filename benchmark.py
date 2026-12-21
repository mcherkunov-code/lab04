import time
import csv

from algolab.sorts import insertion_sort, merge_sort
from algolab.generators import (
    random_list,
    sorted_list,
    reverse_list,
    almost_sorted_list,
    duplicates_list
)


def measure_time(sort, numbers):
    total = 0

    for i in range(5):
        arr = numbers.copy()

        start = time.perf_counter()
        sort(arr)
        end = time.perf_counter()

        total += end - start

    return total / 5


def benchmark():
    sizes = [100, 1000, 10000]

    generators = [
        random_list,
        sorted_list,
        reverse_list,
        almost_sorted_list,
        duplicates_list
    ]

    sorts = [insertion_sort, merge_sort]

    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Size", "Generator", "Sort", "Time (sec)"])

        for size in sizes:
            for generator in generators:
                numbers = generator(size)

                for sort in sorts:
                    average = measure_time(sort, numbers)
                    average = round(average, 8)

                    writer.writerow([
                        size,
                        generator.__name__,
                        sort.__name__,
                        average
                    ])

                    print(size, generator.__name__,
                          sort.__name__, average)


if __name__ == "__main__":
    benchmark()