import numpy as np
from collections import deque

ATOM = str


graph: dict[ATOM, list[ATOM]] = {
    "O": ["H1", "H2"],
    "H1": ["O"],
    "H2": ["O"],
}


def deg_vertex(atom: ATOM) -> int:
    return len(graph[atom])


nodes = ["O", "H1", "H2"]
index = {node: idx for idx, node in enumerate(nodes)}

matrix = np.zeros((len(nodes), len(nodes)), dtype=int)

matrix[index["O"], index["H1"]] = 1
matrix[index["O"], index["H2"]] = 1
matrix[index["H1"], index["O"]] = 1
matrix[index["H2"], index["O"]] = 1


def dfs(graph, vertex, visited=None):
    if visited is None:
        visited = set()

    visited.add(vertex)
    print(vertex, end=" ")

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def bfs(graph, start):
   visited = {start}
   queue = deque([start])
   
   while queue:
       vertex = queue.popleft()
       print(vertex, end=" ")

       for neighbor in graph[vertex]:
           if neighbor not in visited:
               queue.append(neighbor)
               visited.add(neighbor)

   
if __name__ == '__main__':
    print(matrix)
    dfs(graph, "O")
    print()
    bfs(graph, "O")
    print()

