import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

G = nx.Graph()
G.add_edges_from([
    (1,2,{'weight':0.5}),
    (1,4,{'weight':2}),
    (1,3,{'weight':0.9}),
    (3,2,{'weight':0.3}),
    (3,4,{'weight': 1.5})
])
for u,v,data in G.edges(data = True):
    print(f"the weight between {u} and {v} are {data['weight']}")
pos = nx.spring_layout(G)
nx.draw(G,pos = pos,with_labels=True)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,edge_labels=labels,pos = pos)
plt.show();