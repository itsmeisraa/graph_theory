import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

M = np.array([
    (0,1,1,1),
    (1,0,1,1),
    (1,1,0,1),
    (1,1,1,0)
])
G = nx.Graph(M);
nx.draw(G,with_labels=True)
plt.show();