import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph();
G.add_edges_from([
    (1,2),
    (2,3),
    (3,6),
    (4,5),
    (5,6),
    (6,9),
    (7,8),
    (8,9),
    (7,4),
    (4,1),
    (2,5),
    (5,8),
])
pos = {
    1: (0, 2),
    2: (1, 2),
    3: (2, 2),
    4: (0, 1),
    5: (1, 1),
    6: (2, 1),
    7: (0, 0),
    8: (1, 0),
    9: (2, 0),
}
nx.draw(G,pos = pos,with_labels=True)
plt.show()