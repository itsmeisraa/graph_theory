import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

graph = {
    1:[2,4,0],
    0:[1,2],
    3:[6],
}
G = nx.Graph(graph)
nx.draw(G,with_labels=True)
plt.show()