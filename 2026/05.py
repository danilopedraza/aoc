from itertools import count
from typing import Generator
from decimal import DivisionUndefined
import dataclasses

@dataclasses.dataclass(frozen=True, slots=True)
class ToOctal:
    ...

@dataclasses.dataclass(frozen=True, slots=True)
class DeleteRightmost:
    ...

@dataclasses.dataclass(frozen=True, slots=True)
class Multiply:
    number: int

@dataclasses.dataclass(frozen=True, slots=True)
class Divide:
    number: int

@dataclasses.dataclass(frozen=True, slots=True)
class Replace:
    before: int
    after: int

@dataclasses.dataclass(frozen=True, slots=True)
class Append:
    number: int

Instruction = ( ToOctal
    | DeleteRightmost
    | Multiply
    | Divide 
    | Replace
    | Append )

def parseInstruction(text: str) -> Instruction:
    assert text[0] == '['
    assert text[-1] == ']'
    text = text[1:-1]
    match text:
        case 'oct':
            return ToOctal()
        case 'bksp':
            return DeleteRightmost()
        case inst if inst[0] == '*':
            return Multiply(int(inst[1:]))
        case inst if inst[0] == '/':
            return Divide(int(inst[1:]))
        case inst if '->' in inst:
            before, after = inst.split('->')
            return Replace(int(before), int(after))
        case _:
            return Append(int(inst))

def allTriplets(instructions: list[Instruction]) -> Generator[tuple[Instruction, Instruction, Instruction]]:
    for first in instructions:
        for second in instructions:
            for third in instructions:
                yield first, second, third

def computeInstruction(instruction: Instruction, currentValue: int) -> int:
    res = str(currentValue)
    match instruction:
        case ToOctal():
            new = oct(int(res))[2:]
        case DeleteRightmost():
            new = '0' if len(res) == 1 else res[:-1]
        case Multiply(number):
            new = str(int(res) * number)
        case Divide(number):
            new = str(int(res) // number)
        case Replace(before, after):
            before, after = str(before), str(after)
            new = res.replace(before, after)
        case Append(number):
            new = str(number) if res == '0' else res + str(number)
    if len(new) >= 5:
        return currentValue
    return int(new)

def computeValue(instructions: list[Instruction]) -> int:
    res = 0
    for inst in instructions:
        res = computeInstruction(inst, res)
    return res

def allResultsFromTriplets(instructions: list[Instruction]) -> set[int]:
    return set(computeValue(list(triplet)) for triplet in allTriplets(instructions))

def allResults(instructions: list[Instruction]) -> set[int]:
    res = set()
    stack = [0]
    while len(stack) > 0:
        val = stack.pop()
        if val in res:
            continue
        res.add(val)
        for instruction in instructions:
            stack.append(computeInstruction(instruction, val))
    return res

if __name__ == '__main__':
    with open('05.in', 'r') as f:
        instructions = list(map(parseInstruction, f.read().split()))
    print(sum(allResultsFromTriplets(instructions)))
    print(sum(allResults(instructions)))
