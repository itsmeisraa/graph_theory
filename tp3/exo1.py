
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

graph = {
    1: [2, 3, 4],
    2: [1, 3, 4],
    3: [1, 2, 3]
}

G = nx.Graph(graph)

def is_regular(G):
    degrees = dict(nx.degree(G))

    first_degree = list(degrees.values())[0]

    for degree in degrees.values():
        if degree != first_degree:
            return False

    return True


print("Is the graph regular?", is_regular(G))

nx.draw(
    G,
    with_labels=True,
    edge_color="red",
    arrows=True,
    arrowsize=20,
    node_color="lightblue",
    node_size=1000
)

plt.show()
