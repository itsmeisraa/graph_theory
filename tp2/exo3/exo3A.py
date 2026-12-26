import networkx as nx
import matplotlib.pyplot as plt

fig, (ax, ax1, ax2) = plt.subplots(1, 3, figsize=(15, 5))

G = nx.Graph()
G.add_edges_from([
    ('b','a'),
    ('c','b'),
    ('a','d'),
    ('b','c'),
    ('d','c'),
])
nx.draw(G, with_labels=True, ax=ax, node_color='lightcoral')
ax.set_title("Graph 1 (Undirected)")

DG1 = nx.DiGraph()

DG1.add_edges_from([
    (1,5),
    (1,3),
    (4,2),
    (5,2),
    (3,5),
])
nx.draw(DG1, with_labels=True, ax=ax1, node_color='lightcoral', arrows=True)
ax1.set_title("DG1 (Directed with arrows)")

DG2 = nx.DiGraph()

DG2.add_edges_from([
    ('a',2),
    (1,'b'),
    ('b','a'),
    (1,2),
])
nx.draw(DG2, with_labels=True, ax=ax2, node_color='lightcoral', arrows=True)
ax2.set_title("DG2 (Mixed types)")

plt.tight_layout()
plt.show()