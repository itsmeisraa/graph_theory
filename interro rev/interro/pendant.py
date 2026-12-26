import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

def has_pendant(g):
    for u in g.nodes():
        if g.degree(u) == 1:
            return True
    return False
G = nx.Graph()
G.add_edges_from([
    (1,2),
    (2,3),
    (3,4)
])
print(f" the bool value if the grpah has an pandant : {has_isolated(G)}")
