# Graph mining methodology

## From graph construction to inference
Specify what nodes and edges mean, direction, weighting, duplicate handling, self-loop policy, missing observations and time granularity. Preserve raw inputs; store derived graph transformations separately. Report number of vertices, number of edges, density, components and degree distribution before choosing methods.

## Centrality
Degree is local. Betweenness counts the fraction of shortest paths passing through a node, excluding endpoints in the standard definition. Closeness uses inverse mean distance and needs a convention for disconnected graphs. PageRank uses a damped random walk with teleportation. High centrality can result from data collection bias and is not proof of causal importance.

## Community detection
Modularity compares within-group edge mass against a configuration-style null model. Louvain and Leiden are heuristics; the latter addresses disconnected communities. Resolution affects scale. Compare modularity, stability over seeds, and NMI or ARI against independent labels when available. External labels may encode a different notion of community.

## Motifs and subgraphs
Triangles and wedges are local structures. For simple undirected graphs, triangle count = sum of per-node triangle counts / 3. Induced open wedges = sum_v choose(deg(v),2) - 3T. A count is not significance: compare a relevant null ensemble. Frequent subgraph mining across a collection of graphs is a different task involving support and subgraph isomorphism; the current toolkit provides motif counts rather than gSpan.

## Embeddings and prediction
Spectral embeddings derive coordinates from eigenvectors; random-walk embeddings learn from context sequences. Use downstream performance and stability, not only attractive 2D scatter plots. Link prediction compares candidate nonedges; Jaccard, Adamic-Adar and preferential attachment are classical baselines. Remove held-out positives before computing any feature; sample negatives from the original nonedges. A random split evaluates held-out edge reconstruction, not future events. For temporal prediction, split by time and use only past information.

## Reproducible protocol
Use a fixed preprocessing policy, document software versions and seed, define validation and test separately, report variability across independent splits, and never tune on test labels. AUROC and average precision depend on the negative-sampling scheme; report the scheme and prevalence. For node classification, distinguish transductive from inductive evaluation. For graph classification, avoid train/test duplicates and related-graph leakage.

## Applications
Communication networks: brokerage and communities. Citation networks: node labels and link prediction. Molecular graphs: graph-level properties. Recommenders: bipartite interactions. Infrastructure: robustness and routing. Each application needs domain-specific edge semantics and validation.
