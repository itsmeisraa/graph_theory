import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
d= {
    1:{2:{'weight':0.7}},
    2:{3:{'weight':0.9}},
    0:{3:{'weight':0.1},
        2:{'weight':0.5},
        1:{'weight':0.4}
     }
}

G = nx.DiGraph(d);
# Question 2: Must match the exact key 'weight' used in d
p = nx.get_edge_attributes(G,"weight") 
print(p)
for u,v in G.edges():
    if G.has_edge(u,v) == True:
        print(f"the weight of the nodes {u} and {v} is {G[u][v]['weight']}")
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True)
#you should memorise this to print the weight of each graph
nx.draw_networkx_edge_labels(G, pos, edge_labels=p) 
plt.show()
