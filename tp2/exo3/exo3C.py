import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
graph = {
    'A':['B','C'],
    'B':['C','D'],
    'C':['D'],
    'D':['C'],
    'E':['F'],
    'F':['C'],
}
G = nx.DiGraph(graph);
nx.draw(G,with_labels=True)
plt.show()
