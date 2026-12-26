import networkx as nx
import matplotlib.pyplot as plt
# here we do this always to do two graphs in the same fig
fig,(ax,ax1) = plt.subplots(1,2,figsize=(12,5)) 

G = nx.DiGraph()
G.add_edges_from([
    (1,2),
    (2,1),
    (3,3),
    (1,3)
])
pos = nx.spring_layout(G)
ax.set_title("Figure 1: the Graph G ", fontsize=14, pad=12)
G1 = nx.Graph()
G1.add_edges_from([
    (1,2),
    (3,4),
    (1,3)
])
pos1 = nx.circular_layout(G1)
ax1.set_title("Figure 2: the graph G1 ", fontsize=14, pad=12)
nx.draw(G,pos = pos,ax = ax,with_labels=True,node_color='lightpink')
nx.draw(G1,pos = pos1,ax = ax1,with_labels=True,node_color='lightblue')
plt.show()


