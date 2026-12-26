
import networkx as nx
import numpy as np

M = np.array([
    (1, 0, 1, 0),
    (0, 0, 1, 1),
    (1, 1, 1, 1),
    (0, 0, 1, 1)
])

G = nx.DiGraph(M)

def isregular(matrix):
    G = nx.DiGraph(matrix)

    degree = dict(G.degree())
    degrees = list(degree.values())

    for i in range(len(degrees) - 1):
        if degrees[i + 1] != degrees[i]:
            return False

    return True

print(isregular(M))
