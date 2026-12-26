import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

fig,(ax1,ax2) = plt.subplots(1,2,figsize=(15,12))
M = np.array([
    (0,0,1,0,0,0),
    (1,0,0,0,1,0),
    (0,0,0,0,1,0),
    (0,0,0,0,0,0),
    (0,0,0,1,1,0),
    (0,0,0,1,1,0)
])
label1= {
    0: 'a',
    1: 'b',
    2: 'c',
    3: 'd',
    4: 'e',
    5: 'f'
}
m = np.array([
    (0,1,0,1),
    (1,0,0,1),
    (0,0,0,1),
    (1,1,0,0)
]) 
G1 = nx.Graph(m);
G = nx.DiGraph(M)
ax1.set_title("imene graph")
ax2.set_title("just tried another one")
label2 = nx.get_edge_attributes(G,'weight')
pos = nx.spring_layout(G)
nx.draw(G1,ax = ax2,with_labels=True,pos = pos)
nx.draw(G,ax = ax1,with_labels=True,pos = pos,labels=label1)
nx.draw_networkx_edge_labels(G,edge_labels=label2,font_color='red',pos = pos,ax=ax1)
plt.show()