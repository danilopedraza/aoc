import copy
from collections import defaultdict

def parseNode(text: str) -> tuple[int, list[int]]:
    node, neighbors = text.split('-')
    node = int(node)
    neighbors = list(map(int, neighbors.split(',')))
    return node, neighbors

def createGraph(nodes: list[tuple[int, list[int]]]) -> dict[int, list[int]]:
    res = defaultdict(list)
    for node, neighbors in nodes:
        for neighbor in neighbors:
            res[node].append(neighbor)
            res[neighbor].append(node)
    return res

def removeBorder(graph: dict[int, list[int]]) -> dict[int, list[int]]:
    insideNodes = set(filter(lambda node: len(graph[node]) == 4, graph))
    return {
        node: list(filter(lambda node: node in insideNodes, graph[node]))
        for node in insideNodes
    }

def core(graph: dict[int, list[int]]) -> int:
    while len(graph) > 1:
        graph = removeBorder(graph)
    return next(iter(graph))

if __name__ == '__main__':
    with open('06.in', 'r') as f:
        nodes = list(map(parseNode, f.read().splitlines()))
    print(core(createGraph(nodes)))
