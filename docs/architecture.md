# Engineering architecture

The project separates graph semantics from algorithms and presentation.

```mermaid
flowchart LR
  A[Input edges] --> B[Validation and graph construction]
  C[Seeded synthetic generators] --> B
  B --> D[NetworkX data model]
  D --> E[Analytics and mining]
  D --> F[CSR conversion]
  F --> G[Optional native Rust BFS]
  D --> H[Dense PyTorch GCN]
  E --> I[Reports and notebooks]
  G --> I
  H --> I
  J[Browser graph engine] --> K[Live SVG and matrix plots]
```

| Module | Contract |
|---|---|
| graphlab.graphs | Explicit direction, nonnegative finite weights, duplicate aggregation, isolated-node support |
| graphlab.analysis | Descriptors, centrality, symmetric Laplacian spectrum, row-stochastic walks, Louvain |
| graphlab.mining | Simple undirected motifs and holdout-safe link scoring |
| graphlab.native | Unweighted outgoing-neighbor shortest distances, omit unreachable nodes |
| native | Validated CSR offsets and indices, queue-based BFS, GIL released for traversal |
| graphlab.gnn | Symmetric normalized adjacency and differentiable dense GCN |
| docs/graph-math.js | Small simple-graph browser model, independent of Python and Rust |

Adjacency lists/CSR need O(n+m) storage. Dense adjacency needs O(n²). BFS requires O(n+m) work. Dense eigensolvers require roughly O(n³) work. Exact betweenness can become expensive; use approximation and document its parameters. Enumerating all nonedges is quadratic; the provided link split is a small-graph reference.

The native binding converts Python lists to Rust vectors on each call; benchmark end-to-end before choosing it. No zero-copy, SIMD-specific, GPU, native community-detection or sparse GNN guarantee is made.

The original pipeline remains under src. Its default cleaning removes loops and isolates, which may alter graph properties. New graphlab construction retains loops and supplied isolated nodes deliberately. Use explicit policies and do not mix the two conventions in one experiment.

## Browser lab and deployment

The graph explorer computes simple unweighted graph families and traversal locally in JavaScript. It uses no remote scripts or APIs. Enable Pages with GitHub Actions in repository settings, then run Deploy Graph Explorer. Browser CI exercises the offline page, tests edge editing and traversal, and uploads viewport screenshots. Hosting is a separate verification step.
