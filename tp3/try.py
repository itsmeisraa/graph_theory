import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

graph = {
    1:[2,3,4],
    2:[1,3,4],
    3:[1,2,3]
    }
G = nx.Graph(graph)
# G.clear() it deleted the nodes and edges 
# nx.strongly_connected_components(G) for directed graph
# nx.connected_components(G) for undirected graphs 
# print(list((dict(nx.degree(G)))))  [1, 2, 3, 4]
# print(list((dict(nx.degree(G)).values()))) [3, 3, 4, 2] its the degree
# G1 = nx.to_directed(G) it shows the graoh but directed 
# G1 = nx.complete_graph(5) it creates a completed graph with 5 vertix 
# G1 = nx.complete_bipartite_graph(3,5) 

nx.degree(G)
nx.draw(
    G,
    with_labels=True,
    edge_color="red",
    arrows=True,
    arrowsize=20,
    node_color="lightblue",
    node_size=1000
)
plt.savefig("path.png")
plt.show()

