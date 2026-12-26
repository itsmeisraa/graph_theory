import networkx as nx
import matplotlib.pyplot as plt

fig,(ax2,ax1) = plt.subplots(1,2,figsize=(10,5))
G = nx.Graph();
G.add_edges_from([
    (1,2),
    (2,3),
    (1,3)
])
pos1 = {
    1:(2,2),
    2:(0,1),
    3:(1,0)
}
ax1.set_title("Graph 2")
nx.draw(
    G,
    pos = pos1,
    ax = ax1,
    with_labels=True,
    node_color='lightgreen'
)
S = nx.Graph();
S.add_edges_from([
    (1,2),
    (2,3),
    (3,4),
    (2,3),
    (4,1)
])
ax2.set_title("Graph 1 ")
pos2 = {
    1:(3,1),
    2:(2,3),
    3:(0,2),
    4:(1,0)
}
nx.draw(
    S,
    pos = pos2,
    with_labels=True,
    ax = ax2,
    node_color='lightblue'
)
plt.show();