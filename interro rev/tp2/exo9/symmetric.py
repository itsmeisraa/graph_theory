import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

M = np.array([
    (1, 1, 0),
    (0, 1, 0),
    (1, 1, 1)
])

G = nx.DiGraph(M)

def issymmetric(matrix):
    l = len(matrix)
    for i in range(l):
        for j in range(i + 1, l):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

print(f"Is the graph symmetric? {issymmetric(M)}")

pos = nx.spring_layout(G)
nx.draw(G, with_labels=True, pos=pos, connectionstyle="arc3,rad=0.1")
plt.show()