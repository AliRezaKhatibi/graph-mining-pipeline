# Graph machine learning and deep learning

## Message passing
A message-passing layer aggregates neighbor representations and updates each node. A permutation-equivariant aggregation such as sum or mean is invariant to neighbor order. A GCN uses H_next = activation(S H W), where S = D^(-1/2)(A+I)D^(-1/2). GraphSAGE samples and aggregates neighborhoods; GAT learns attention weights. A graph-level model adds a permutation-invariant readout.

## Learning tasks
Node classification predicts attributes of vertices. Link prediction scores pairs. Graph classification or regression produces graph-level outputs. Self-supervised learning uses pretext objectives such as masked features or contrastive pairs; augmentation must respect semantics. Temporal learning updates state based on time-ordered interactions.

## Engineering
Dense adjacency is O(n^2) memory and dense multiplication can be expensive. Production workloads commonly use sparse edge indices, sampled neighborhoods, mini-batching, partitioning and accelerated kernels. The provided GCN is an educational dense PyTorch model for small graphs. The optional Rust BFS kernel accelerates a separate traversal path, not gradient computation.

## Failure modes
Over-smoothing makes node representations less distinguishable; over-squashing compresses information from large neighborhoods; heterophily may invalidate a neighbor-similarity assumption. Graph leakage occurs when test edges or labels affect training features or split construction. Report how adjacency, labels and timestamps are available at prediction time.

## Baselines
Compare majority class, feature-only MLP, classical structural features and a GCN with the same split. Use validation to select hyperparameters, freeze the protocol, then evaluate test performance. Report mean and variation across seeds. The small Karate Club notebook is illustrative, not a claim of state-of-the-art performance.

## Next steps
GraphSAGE, GAT, graph transformers, heterogeneous and temporal GNNs, graph foundation models and scalable distributed learning are reading directions. Full implementations and large-scale benchmarking remain future work.
