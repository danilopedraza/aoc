import dataclasses

@dataclasses.dataclass(slots=True, frozen=True)
class At:
    x: int
    y: int

@dataclasses.dataclass(slots=True, frozen=True)
class Between:
    left: str
    right: str

@dataclasses.dataclass(slots=True, frozen=True)
class From:
    startingPoint: str
    dx: int
    dy: int

Indication = At | Between | From

def parseIndication(indication: str) -> tuple[str, Indication]:
    name, instruction = indication.split(' is ')
    instruction = instruction.split()
    if instruction[0] == 'at':
        x, y = instruction[1].split(',')
        return name, At(int(x), int(y))
    if instruction[0] == 'between':
        left, right = instruction[1], instruction[3]
        return name, Between(left, right)
    if instruction[1] == 'from':
        startingPoint = instruction[2]
        dx, dy = instruction[0].split(',')
        return name, From(startingPoint, int(dx), int(dy))
    raise Exception(f'Unknown indication: {indication}')

def coordinates(name: str, indications: dict[str, Indication], cache: dict[str, tuple[int, int]] = {}) -> tuple[int, int]:
    if res := cache.get(name):
        return res
    indication = indications[name]
    match indication:
        case At(x, y):
            res = (x, y)
        case Between(left, right):
            left_x, left_y = coordinates(left, indications, cache)
            right_x, right_y = coordinates(right, indications, cache)
            res = (
                (left_x + right_x) // 2,
                (left_y + right_y) // 2,
            )
        case From(startingPoint, dx, dy):
            starting_x, starting_y = coordinates(startingPoint, indications, cache)
            res = (
                starting_x + dx,
                starting_y + dy,
            )
    cache[name] = res
    return res

if __name__ == '__main__':
    with open('07.in', 'r') as f:
        indications = dict(map(parseIndication, f.read().splitlines()))
    cache = {}
    x, y = coordinates('SHOVEL', indications, cache)
    print(f'{x},{y}')
