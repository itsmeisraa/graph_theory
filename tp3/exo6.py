import numpy as np

def trouver_circuit(arcs):
    
    n = max(max(u, v) for u, v in arcs)
    M = np.zeros((n, n), dtype=int)
    for u, v in arcs:
        M[u - 1, v - 1] = 1

    for _ in range(n):
        for i in range(n):
            if M[i].sum() == 0 or M[:, i].sum() == 0:
                M[i, :] = 0  
                M[:, i] = 0  

    if M.sum() == 0:
        return None

    chemin = [int(np.where(M.sum(axis=1) > 0)[0][0])]
    while True:
        v = int(np.where(M[chemin[-1]] == 1)[0][0])
        if v in chemin:
            return [x + 1 for x in chemin[chemin.index(v) :] + [v]]
        chemin.append(v)


arcs = [(1, 2), (2, 1), (2, 3), (2, 4), (4, 2), (4, 5), (5, 1)]
print("Circuit :", trouver_circuit(arcs))  # [1, 2, 1