import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

M = np.array([
    (0,0,0),
    (1,1,0),
    (1,1,1)
])
G = nx.Graph(M)
def isreflexive(matrix):
    l = len(matrix)
    for i in range(l):
        if matrix[i][i] == 0:
            return False
    return True
print(f"the bool value if the graph is reflexive is : {isreflexive(M)}")
nx.draw(G,with_labels=True)
plt.show()