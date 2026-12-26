import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

G = nx.Graph();
G.add_edges_from([
    (1,2),
    (2,3),
    (3,1),
    (4,5),
    (5,6),
    (6,4),
])
pos = {
    1:(1,0),
    2:(0,2),
    3:(2,2),
    4:(0,1),
    5:(2,1),
    6:(1,3)
    
}
nx.draw(G,pos = pos,with_labels=True)
plt.show();