import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
m = np.array([
    (0,1,0,1),
    (1,0,0,1),
    (0,0,0,1),
    (1,1,0,0)
])
G = nx.Graph(m);
new_names={ 0:'A', 1:'B',2:'C',3:'D'}
G = nx.relabel_nodes(G, new_names)
nx.draw(G,with_labels=True)
plt.show();