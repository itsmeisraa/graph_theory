

# ============================================================
# 1. BASIC GRAPH
# ============================================================
print("\n--- 1. BASIC GRAPH ---")

V = ["A", "B", "C", "D"]
E = [("A","B"), ("A","C"), ("B","C"), ("C","D")]

print("Vertices V :", V)
print("Edges E    :", E)
print("Order |V|  :", len(V))
print("Size  |E|  :", len(E))

# neighbours of C
neighbours_C = []
for (u, v) in E:
    if u == "C":
        neighbours_C.append(v)
    if v == "C":
        neighbours_C.append(u)
print("Neighbours of C :", neighbours_C)


# ============================================================
# 2. SIMPLE GRAPH vs MULTIGRAPH
# ============================================================
print("\n--- 2. SIMPLE GRAPH vs MULTIGRAPH ---")

E_simple = [("A","B"), ("B","C")]
print("Simple graph edges :", E_simple)

# check loop
has_loop = False
for (u, v) in E_simple:
    if u == v:
        has_loop = True

# check parallel edges
has_parallel = False
for i in range(len(E_simple)):
    for j in range(i + 1, len(E_simple)):
        if E_simple[i] == E_simple[j] or E_simple[i] == (E_simple[j][1], E_simple[j][0]):
            has_parallel = True

print("Simple? no loop :", not has_loop)
print("Simple? no parallel edges :", not has_parallel)

E_multi = [("A","B"), ("A","B"), ("B","C")]
count_AB = 0
for (u, v) in E_multi:
    if (u, v) == ("A","B") or (u, v) == ("B","A"):
        count_AB += 1
print("MultiGraph A-B count :", count_AB)


# ============================================================
# 3. DEGREE, PENDANT, ISOLATED
# ============================================================
print("\n--- 3. DEGREES ---")

V3 = ["A", "B", "C", "D"]
E3 = [("A","B"), ("B","C"), ("C","D")]

degrees = {}
for v in V3:
    d = 0
    for (u, w) in E3:
        if u == v: d += 1
        if w == v: d += 1
    degrees[v] = d

for v in V3:
    print("  degree of", v, "=", degrees[v])

pendant = []
isolated = []
for v in V3:
    if degrees[v] == 1:
        pendant.append(v)
    if degrees[v] == 0:
        isolated.append(v)

print("Pendant vertices  :", pendant)
print("Isolated vertices :", isolated)


# ============================================================
# 4. COMPLETE GRAPH AND COMPLEMENT
# ============================================================
print("\n--- 4. COMPLETE + COMPLEMENT ---")

# K4 with names A, B, C, D
V4 = ["A", "B", "C", "D"]
K4_E = []
for i in range(len(V4)):
    for j in range(i + 1, len(V4)):
        K4_E.append((V4[i], V4[j]))

print("K4 edges :", K4_E)
print("K4 edge count :", len(K4_E), " (expected n(n-1)/2 =", len(V4)*(len(V4)-1)//2, ")")

for v in V4:
    d = 0
    for (u, w) in K4_E:
        if u == v: d += 1
        if w == v: d += 1
    print("  degree of", v, "=", d)

# Complement
E4 = [("A","B"), ("A","C"), ("B","C"), ("C","D")]
comp_E = []
for i in range(len(V4)):
    for j in range(i + 1, len(V4)):
        u, v = V4[i], V4[j]
        already = False
        for (a, b) in E4:
            if (a == u and b == v) or (a == v and b == u):
                already = True
        if not already:
            comp_E.append((u, v))

print("G  edges :", E4)
print("G' edges :", comp_E)


# ============================================================
# 5. SUBGRAPH vs INDUCED SUBGRAPH
# ============================================================
print("\n--- 5. SUBGRAPH vs INDUCED ---")

V5 = ["A","B","C","D"]
E5 = [("A","B"), ("A","C"), ("B","C"), ("C","D")]

sub_V = ["A","B","C"]
sub_E = [("A","B"), ("A","C")]
print("Subgraph on {A,B,C}  :", sub_E)

ind_E = []
for (u, v) in E5:
    if u in sub_V and v in sub_V:
        ind_E.append((u, v))
print("Induced on {A,B,C}   :", ind_E)


# ============================================================
# 6. BIPARTITE AND COMPLETE BIPARTITE
# ============================================================
print("\n--- 6. BIPARTITE ---")

V6 = ["A", "B", "C", "D"]
E6 = [("A","C"), ("A","D"), ("B","C")]

color = {}
bip = True
for start in V6:
    if start in color:
        continue
    color[start] = 0
    queue = [start]
    while queue:
        u = queue.pop(0)
        for (a, b) in E6:
            v = None
            if a == u: v = b
            elif b == u: v = a
            if v is None:
                continue
            if v not in color:
                color[v] = 1 - color[u]
                queue.append(v)
            elif color[v] == color[u]:
                bip = False

print("Bipartite? :", bip)
part0 = [v for v in V6 if color.get(v) == 0]
part1 = [v for v in V6 if color.get(v) == 1]
print("Part 0 :", part0)
print("Part 1 :", part1)

# Complete bipartite K(2,3) with names
setA = ["A", "B"]
setB = ["C", "D", "E"]
K23_E = []
for u in setA:
    for v in setB:
        K23_E.append((u, v))
print("K23 vertices :", len(setA) + len(setB))
print("K23 edges    :", len(K23_E), " (expected m*n =", len(setA)*len(setB), ")")


# ============================================================
# 7. PLANAR GRAPHS (Euler bound test)
# ============================================================
print("\n--- 7. PLANAR (Euler bound test) ---")

# C4 : A-B-C-D-A  -> V=4, E=4
print("C4  : V = 4  E = 4  limit 3V-6 = 6  -> planar OK")

# K5 with names A,B,C,D,E -> V=5, E=10
print("K5  : V = 5  E = 10 limit 3V-6 = 9  -> NOT planar")

# K33 with names A,B,C / D,E,F -> V=6, E=9
print("K33 : V = 6  E = 9  limit 2V-4 = 8  -> NOT planar")


# ============================================================
# 8. ISOMORPHIC GRAPHS
# ============================================================
print("\n--- 8. ISOMORPHIC ---")

# G1 : cycle A-B-C-D-A
V8a = ["A","B","C","D"]
E8a = [("A","B"), ("B","C"), ("C","D"), ("D","A")]

# G2 : cycle A-B-C-D-A but written in a different order
V8b = ["A","B","C","D"]
E8b = [("A","B"), ("A","D"), ("B","C"), ("C","D")]

print("Same #vertices? :", len(V8a) == len(V8b))
print("Same #edges?    :", len(E8a) == len(E8b))

deg_a = []
for v in V8a:
    d = 0
    for (u, w) in E8a:
        if u == v: d += 1
        if w == v: d += 1
    deg_a.append(d)
deg_a.sort(reverse=True)

deg_b = []
for v in V8b:
    d = 0
    for (u, w) in E8b:
        if u == v: d += 1
        if w == v: d += 1
    deg_b.append(d)
deg_b.sort(reverse=True)

print("Degrees G1 :", deg_a)
print("Degrees G2 :", deg_b)
print("Same degree sequence? :", deg_a == deg_b)

# Not isomorphic example
V8c = ["A","B","C","D","E"]
E8c = [("A","B"), ("B","C"), ("C","A"), ("D","E")]     # triangle + edge
V8d = ["A","B","C","D","E"]
E8d = [("A","B"), ("B","C"), ("C","D"), ("D","E")]     # path

deg_c = []
for v in V8c:
    d = 0
    for (u, w) in E8c:
        if u == v: d += 1
        if w == v: d += 1
    deg_c.append(d)
deg_c.sort(reverse=True)

deg_d = []
for v in V8d:
    d = 0
    for (u, w) in E8d:
        if u == v: d += 1
        if w == v: d += 1
    deg_d.append(d)
deg_d.sort(reverse=True)

print("Graph A degrees :", deg_c)
print("Graph B degrees :", deg_d)
print("Same degree sequence? :", deg_c == deg_d)


# ============================================================
# 9. RELATIONS — ALL 5 PROPERTIES (set A = {1,2,3})
# ============================================================
print("\n--- 9. RELATIONS ---")

A = {1, 2, 3}
R = {(1,1), (2,2), (3,3), (1,2), (2,1), (2,3)}

print("Set A      :", A)
print("Relation R :", R)

# Reflexive
reflexive = True
for a in A:
    if (a, a) not in R:
        reflexive = False

# Irreflexive
irreflexive = True
for a in A:
    if (a, a) in R:
        irreflexive = False

# Symmetric
symmetric = True
for (a, b) in R:
    if (b, a) not in R:
        symmetric = False

# Antisymmetric
antisymmetric = True
for (a, b) in R:
    if (b, a) in R and a != b:
        antisymmetric = False

# Transitive
transitive = True
for (a, b) in R:
    for (b2, c) in R:
        if b == b2:
            if (a, c) not in R:
                transitive = False
