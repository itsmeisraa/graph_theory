
import numpy as np

M = np.array([
    (0, 1, 1),
    (1, 0, 1),
    (0, 1, 0)
])

M2 = M @ M
M3 = M2 @ M
M4 = M3 @ M

total_matrix = M + M2 + M3 + M4

# Question 3: Walks of length 4 from a to b
def lengh4path(m, start, end, p):
    l = len(m)

    for i in range(l):
        for j in range(l):
            for k in range(l):
                if (m[start][i] == 1 and
                    m[i][j] == 1 and
                    m[j][k] == 1 and
                    m[k][end] == 1):

                    p.append([start, i, j, k, end])


paths1 = []
lengh4path(M, 0, 1, paths1)

print("Number of walks:", M4[0][1])
print("Walks:", paths1)


# Question 4: Circuits of length 4 starting from b
paths2 = []

lengh4path(M, 1, 1, paths2)

print("Number of circuits:", M4[1][1])
print("Circuits:", paths2)


# Question 5: Walks from a to c of length <= 4

def lengh3path(m, start, end, p):
    l = len(m)

    for i in range(l):
        for j in range(l):
            if m[start][i] == 1 and m[i][j] == 1 and m[j][end] == 1:
                p.append([start, i, j, end])


def lengh2path(m, start, end, p):
    l = len(m)

    for i in range(l):
        if m[start][i] == 1 and m[i][end] == 1:
            p.append([start, i, end])


def lengh1path(m, start, end, p):
    if m[start][end] == 1:
        p.append([start, end])


paths = []

lengh1path(M, 0, 2, paths)
lengh2path(M, 0, 2, paths)
lengh3path(M, 0, 2, paths)
lengh4path(M, 0, 2, paths)

print("Number of walks:", total_matrix[0][2])
print("Walks:", paths)
