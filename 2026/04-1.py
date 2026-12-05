alphabet = "roygbv"

def allRestrictions(badcode: str, programLen: int) -> list[str]:
    res = [set() for _ in range(programLen)]
    for i in range(len(badcode)):
        res[i % programLen].add(badcode[i])

    for i in range(programLen):
        if len(res[i]) == 1 and '?' in res[i]:
            res[i] = list(alphabet)
        elif len(res[i]) == 1:
            res[i] = [next(iter(res[i]))]
        elif len(res[i]) == 2 and '?' in res[i]:
            res[i].remove('?')
            res[i] = [next(iter(res[i]))]
        else:
            res[i] = []
    return res

def allPossibleWords(restrictions: list[str]) -> Generator[str]:
    if not restrictions:
        yield ""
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
