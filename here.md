# Graph Theory & Relations — Simple Memory Sheet

A clean `.md` file you can save and study from.

---

## Graphs

| Concept | Simple words | Quick check |
|---|---|---|
| **Simple graph** | No loops, no double edges | Each pair has at most 1 edge, no `u→u` |
| **Multigraph** | Double edges allowed | Can have 2+ edges between same pair |
| **Complete Kₙ** | Everyone connected to everyone | Edges = `n(n−1)/2`, each degree = `n−1` |
| **Complement G'** | Same vertices, opposite edges | Edge in G' ⟺ not an edge in G |
| **Subgraph** | Pick some vertices + some edges | Don't invent new edges |
| **Induced subgraph** | Pick vertices, keep ALL edges between them | Can't drop an existing edge |
| **Bipartite** | Two groups, edges only between groups | No odd cycle (no triangle) |
| **Complete bipartite Kₘ,ₙ** | Two groups, everyone cross-connected | Edges = `m × n` |
| **Planar** | Can be drawn with no crossing edges | `E ≤ 3V − 6` (simple); `E ≤ 2V − 4` (bipartite) |
| **Isomorphic** | Same shape, different names | Same V, E, degree sequence + matching |

---

## Relations

A relation is a set of ordered pairs `(a, b)`.

| Property | Simple words | Check |
|---|---|---|
| **Reflexive** | Every element points to itself | All `(a,a)` present |
| **Irreflexive** | No element points to itself | No `(a,a)` present |
| **Symmetric** | Every arrow has its reverse | `(a,b)` ⟹ `(b,a)` |
| **Antisymmetric** | No two-way arrows between different elements | `(a,b)` and `(b,a)` ⟹ `a = b` |
| **Transitive** | Two steps give a shortcut | `(a,b)` + `(b,c)` ⟹ `(a,c)` |

---

## Traps to remember

- **Not reflexive** ≠ **irreflexive**. Some loops missing but some present → neither.
- **Antisymmetric** ≠ **not symmetric**. A relation can be both (e.g., only loops).
- A drawing with crossings can still be **planar** — try another drawing.
- Same degree sequence is **necessary** for isomorphism, not **sufficient**.
- **Complement** keeps the same vertices; it only flips which pairs are edges.
- **Subgraph** can drop edges; **induced subgraph** cannot drop edges between chosen vertices.
- **Bipartite** doesn't require equal-sized groups.
- A **loop** adds **2** to a vertex's degree.

---

## fichier
filin = open('zoo.txt', 'r')        # lecture  (le fichier doit se trouver dans le même dossier que le script)
lignes = filin.readlines()          # liste des lignes (avec '\n')
filin.close()

filout = open('zoo2.txt', 'w')      # écriture (écrase le fichier)
for animal in ['poisson', 'abeille', 'chat']:
    filout.write(animal + '\n')     # write n'ajoute PAS de retour à la ligne tout seul
filout.close()
## here we have more things 
print('Diameter =', nx.diameter(G))
print('List of vertices =', G.nodes)
print('List of edges =', G.edges)
print('Neighbors of vertex 0 =', list(G.adj[0]))
print('Adjacency matrix:', nx.to_numpy_array(G))
print('Convert to dict:', nx.to_dict_of_lists(G))
print('Degree dict =', dict(G.degree()))
for s in G.nodes():
    print('Neighbors of vertex', s, ':', list(G[s]))

