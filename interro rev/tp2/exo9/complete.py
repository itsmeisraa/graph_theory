import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
# indirected graph
M = np.array([
     (0,1,1),
     (1,0,1),
     (1,1,0)
 ])
G = nx.Graph(M)
def iscomplete(matrix):
    l = len(matrix)
    for i in range(l):
        for j in range(l):
            if i == j and matrix[i][j] != 0:
                return False
            if i != j and i<j and matrix[i][j] != 1:
                return False
    return True 
    
print(f"the graoh i just entered is {iscomplete(M)} complete")
pos = nx.spring_layout(G)
nx.draw(G,with_labels=True,pos = pos)
plt.show()
# directed graph
# M = np.array([
#     (0,1,1),
#     (1,0,1),
#     (1,1,0)
# ])
# DG = nx.DiGraph(M)
# def iscomplete(matrix):
#     l = len(matrix)
#     for i in range(l):
#         for j in range(l):
#             if i == j :
#                 if(matrix[i][j] == 1):
#                     return False
#             if i != j:
#                 if matrix[i][j] == 0:
#                     return False
#     return True
# print(f"the graoh i just entered is {iscomplete(M)} complete")
# pos = nx.spring_layout(DG)
# nx.draw(DG,with_labels=True,pos = pos)
# plt.show()