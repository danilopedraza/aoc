from math import floor, ceil
from tracemalloc import start
from itertools import count
import dataclasses

@dataclasses.dataclass(frozen=True, slots=True)
class PasswordSpec:
    seed: str
    start: int
    length: int

def parsePasswordSpec(text: str) -> PasswordSpec:
    seed_line, start_line, len_line = text.splitlines()
    seed = seed_line.split()[1]
    start = int(start_line.split()[2])-1
    length = int(len_line.split()[2])
    return PasswordSpec(seed, start, length)

def fixPasswordSpec(spec: PasswordSpec) -> PasswordSpec:
    return PasswordSpec(
        seed=spec.seed,
        start=100000000000000+spec.start,
        length=spec.length,
    )

def extendedSeedAt(index: int, seed: str) -> str:
    if index < len(seed):
        return seed[index]    
    currentIteration = ceil(
        (((8*(index-len(seed)+1)+1) ** 0.5) - 1) / 2
    )
    currentTriangularNumber = (currentIteration * (currentIteration + 1)) // 2
    previousTriangularNumber = currentTriangularNumber - currentIteration

    invertedDelta = index - len(seed) - previousTriangularNumber
    delta = currentIteration - invertedDelta - 1
    predecessorIndex = currentIteration - 1 + delta
    return extendedSeedAt(predecessorIndex, seed)

def password(spec: PasswordSpec) -> str:
    return ''.join(
        map(
            lambda index: extendedSeedAt(index, spec.seed),
            range(spec.start, spec.start+spec.length)
        )
    )

if __name__ == '__main__':
    with open('08.in', 'r') as f:
        spec = parsePasswordSpec(f.read())
    print(password(spec))
    actualSpec = fixPasswordSpec(spec)
    print(password(actualSpec))
