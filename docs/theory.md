# Graph theory: a mathematical reference

## Objects and conventions
A graph G=(V,E) is a set of vertices and a collection of edges. Simple undirected graphs exclude loops and parallel edges. Directed graphs use ordered pairs. Multigraphs allow parallel edges. Weighted graphs attach numerical values to edges; a similarity weight is not automatically a distance. Bipartite graphs admit a partition with no within-part edge. A DAG is a directed acyclic graph. Temporal, heterogeneous and hypergraph data require additional structure and cannot always be reduced to ordinary edges without information loss.

## Counting and connectivity
For a simple undirected graph, sum of degrees = 2m. Density = 2m/[n(n-1)] for n>=2. For a directed loop-free graph, density = m/[n(n-1)]. A connected acyclic undirected graph is a tree, with m=n-1. A connected component is a maximal connected vertex set. Directed graphs distinguish weak and strong connectivity. A bridge is an edge whose removal increases component count; an articulation vertex has the analogous property for vertex removal.

## Matrix representation
Adjacency A[i,j] encodes an edge from i to j. For an undirected nonnegative weighted graph, D[i,i]=sum_j A[i,j], L=D-A. For real x, x^T L x = sum over unordered edges w_ij (x_i-x_j)^2, so L is positive semidefinite. For positive-weight edges, the multiplicity of eigenvalue zero counts connected components of the positive-weight support. An oriented incidence matrix B gives L=BB^T for unit weights. Symmetric normalized Laplacian uses D^(-1/2), with explicit isolated-node conventions.

## Walks and paths
A walk may repeat vertices; a path does not. A cycle returns to its starting vertex with no other repeated vertices. BFS gives unweighted shortest distances in O(n+m) with adjacency lists. DFS gives a search forest in O(n+m). Dijkstra is valid for nonnegative edge lengths; Bellman-Ford handles negative edges but detects reachable negative cycles. Floyd-Warshall computes all-pairs distances in O(n^3). A spanning tree contains all vertices of a connected graph; a minimum spanning tree minimizes total edge cost, not pairwise distances.

## Further topics
Euler circuits use every edge once; a connected graph with all degrees even has an Euler circuit (ignoring isolated vertices). Hamiltonian cycles use every vertex once; existence is NP-complete in general. Proper vertex coloring requires adjacent vertices to have distinct colors. Maximum matching selects edges with disjoint endpoints. Maximum flow in a capacitated directed network equals minimum cut capacity. Planarity asks whether a graph can be embedded without crossings; a particular drawing with crossings does not prove nonplanarity.

## Exercises
1. Prove the handshake lemma by counting endpoint incidences.
2. Compute A, D and L for a four-vertex path and verify L1=0.
3. Give a connected graph whose minimum spanning tree does not preserve all shortest distances.
4. Explain why an odd cycle is not bipartite.
5. Find the number of triangles in K_n: choose any three of its n vertices, so the count is n(n-1)(n-2)/6.

Work through notebooks 01–05, 10 and 16 for executable examples.
