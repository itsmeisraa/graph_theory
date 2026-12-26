import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

def transitive(m):
    l = len(m)
    t = m.copy()
    for k in range(l):
        for i in range(l):
            for j in range(l):
                if m[i][k] and m[k][j] or m[i][j]:
                    t[i][j] = 1
    return t

M = np.array([
    (0,1,0,0,0,0,0,1),
    (0,0,0,1,1,1,0,0),
    (0,0,0,0,0,0,0,0),
    (0,0,1,0,0,0,0,0),
    (0,0,1,0,0,0,0,0),
    (0,0,0,0,0,0,0,0),
    (1,0,0,0,0,0,0,0),
    (1,0,0,0,0,0,0,0)
])

names = [1,2,3,4,5,6,7,8]
labels = {i: names[i] for i in range(len(names))}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

G = nx.DiGraph(M)
pos = nx.spring_layout(G, seed=1)
ax1.set_title("the original graph")
nx.draw(G, ax=ax1, pos=pos, labels=labels, with_labels=True)

tran = transitive(M)
print("the transitive closure is:")
print(tran)
S = nx.DiGraph(tran)
pos2 = nx.spring_layout(S, seed=1)
ax2.set_title("the transitive graph")
nx.draw(S, ax=ax2, pos=pos2, labels=labels, with_labels=True)
plt.show()