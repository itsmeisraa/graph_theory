import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
d = {
    'a':{'b':{'weight': 1}
         
        },
    'b':{'d':{'weight': 1},
          'c':{'weight': 1}    
    },
    'c':{
        'a':{'weight': 1}
    },
    'e':{
        'f':{'weight': 1},
        'd':{'weight': 1}
    },
    'f':{
        'd':{'weight': 1}
    }
}
G = nx.DiGraph(d)
labels = nx.get_edge_attributes(G,'weight')
pos = nx.spring_layout(G)
nx.draw(G,pos = pos,with_labels=True,node_color='blue');
nx.draw_networkx_edge_labels(G,edge_labels=labels,font_color='red',pos=pos)
plt.show()