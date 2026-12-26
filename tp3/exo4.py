import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

def sommes_lignes_matrice(m):
    l = len(m)
    V = []
    for i in range(l):
        s = 0
        for j in range(l):
            s = s + m[i][j]
        V.append(s)
    return V

def degre_entrant(m):
    l = len(m)
    v = []
    for i in range(l):
        s = 0
        for j in range(l):
            if m[j][i] == 1:
                s = s + 1
        v.append(s)          # ← append INSIDE for i, AFTER the inner loop
    return v                 # ← return OUTSIDE for i