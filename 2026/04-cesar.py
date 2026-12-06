import sys

alphabet = 'roygbv'

def solveGroup(group: set[str]) -> str:
    match (len(group), '?' in group):
        case (1, True):
            return alphabet
        case (1, False):
            return next(iter(group))
        case (2, True):
            group.remove('?')
            return next(iter(group))
        case _:
            return ''

def allRestrictions(badcode: str, programLen: int) -> list[str]:
    groups = (
        set(badcode[j] for j in range(i, len(badcode), programLen))
        for i in range(programLen)
    )
    return list(map(solveGroup, groups))

def allPossibleWords(restrictions: list[str]) -> Generator[str]:
    if not restrictions:
        yield ''
        return
    for c in restrictions[0]:
        for word in allPossibleWords(restrictions[1:]):
            yield c + word

def allFixedLenPrograms(badcode: str, programLen: int) -> Generator[str]:
    restrictions = allRestrictions(badcode, programLen)
    yield from allPossibleWords(restrictions)

def allPrograms(badcode: str) -> Generator[str]:
    for wordlen in range(1, len(badcode) + 1):
        yield from allFixedLenPrograms(badcode, wordlen)

def shortProgram(badcode: str) -> str | None:
    return next(programCandidates(badcode, allRestrictions(badcode)))

if __name__ == '__main__':
    with open('04.in', 'r') as f:
        badcodes = f.read().splitlines()
    print(sum(len(next(allPrograms(badcode))) for badcode in badcodes))
    sys.setrecursionlimit(2000)
    print(len(next(allPrograms(''.join(badcodes)))))
