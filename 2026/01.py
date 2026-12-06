from collections import defaultdict
from math import prod
from typing import Iterable

def histogram(numbers: Iterable[int]) -> dict[int, int]:
    counts = defaultdict(int)
    for number in numbers:
        counts[number] += 1
    return counts

def keys(numbers: Iterable[int]) -> tuple[int, int]:
    counts = histogram(numbers)
    sortedByFrequency = sorted(counts, key=lambda num: counts[num])
    first_key = prod(sortedByFrequency[-3:])
    second_key = prod(sortedByFrequency[:3])
    return first_key, second_key

if __name__ == '__main__':
    with open('01.in', 'r') as f:
        numbers = map(int, f.read().splitlines())

    print(*keys(numbers))
