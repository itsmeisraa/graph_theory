import matplotlib.pyplot as plt
import networkx as nx
fig, (ax1, ax2) = plt.subplots(1,2,figsize=(12,5))
G = nx.DiGraph()
G.add_nodes_from(["a", "b", "c", "d"])
G.add_edges_from([("b", "a"), ("c", "b"), ("a", "d"), ("b", "c"), ("d", "c")])

G_complement = nx.DiGraph()
G_complement.add_nodes_from(G.nodes())

# Use standard nested loops to find missing edges
nodes = list(G.nodes())
for u in nodes:
  for v in nodes:
    # Skip self-loops (a node pointing to itself)
    if u == v:
      continue

    # If the edge does NOT exist in G, add it to the complement
    if not G.has_edge(u, v):
      G_complement.add_edge(u, v)

print("Complement edges:", list(G_complement.edges()))
nx.draw(G,ax = ax1,with_labels=True, node_color="skyblue", 
        node_size=800, font_size=12, font_weight="bold", edge_color="gray")
nx.draw(G_complement,ax = ax2, with_labels=True, node_color="pink", arrows=True)
plt.show()
