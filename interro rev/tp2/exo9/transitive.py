import networkx as nx
import numpy as np
import matplotlib.pylab as plt

M = np.array([
    (1,1,1,1),
    (0,1,0,1),
    (1,0,0,1),
    (1,1,0,0)
])
G = nx.DiGraph(M)
def istransitive(matrix):
    l = len(matrix)
    for i in range(l):
        for j in range(l):
            for k in range(l):
                if matrix[i][j] == 1 and matrix[j][k] == 1 and matrix[i][k] != 1:
                    return False
    return True

print(f"the bool value if this graph is transitive is {istransitive(M)}")
nx.draw(G,with_labels=True)
plt.show()