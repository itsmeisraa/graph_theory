import numpy as np


def no_circuits(arcs):
    n = max(max(u, v) for u, v in arcs)
    M = np.zeros((n, n), dtype=int)
    for u, v in arcs:
        M[u - 1, v - 1] = 1

    while M.size > 0 and np.any(M.sum(axis=1) == 0):
        idx = np.where(M.sum(axis=1) == 0)[0][0]
        M = np.delete(M, idx, axis=0)
        M = np.delete(M, idx, axis=1)
    return M.size == 0

arcs1 = [
    (1, 2),
    (1, 8),
    (2, 4),
    (2, 5),
    (2, 6),
    (4, 3),
    (5, 3),
    (5, 7),
    (7, 1),
    (8, 1),
]
arcs2 = [
    (1, 2),
    (1, 7),
    (1, 8),
    (2, 4),
    (2, 5),
    (2, 6),
    (3, 5),
    (4, 3),
    (4, 5),
    (5, 7),
]

print("G1 has NO circuits:", no_circuits(arcs1)) 
print("G2 has NO circuits:", no_circuits(arcs2))  