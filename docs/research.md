# Research reading map

Selected references for further study, not a systematic review or claims of paper reproduction.

| Topic | Primary source |
|---|---|
| PageRank | Page et al., The PageRank Citation Ranking (1999), https://ilpubs.stanford.edu:8090/422/ |
| Modularity | Newman, Modularity and community structure in networks (2006), https://doi.org/10.1073/pnas.0601602103 |
| Louvain | Blondel et al., Fast unfolding of communities in large networks (2008), https://arxiv.org/abs/0803.0476 |
| DeepWalk | Perozzi et al. (2014), https://arxiv.org/abs/1403.6652 |
| Node2Vec | Grover and Leskovec (2016), https://arxiv.org/abs/1607.00653 |
| GCN | Kipf and Welling (2017), https://arxiv.org/abs/1609.02907 |
| GraphSAGE | Hamilton et al. (2017), https://arxiv.org/abs/1706.02216 |
| GAT | Veličković et al. (2018), https://arxiv.org/abs/1710.10903 |
| Leiden | Traag et al. (2019), https://doi.org/10.1038/s41598-019-41695-z |
| OGB | Hu et al. (2020), https://arxiv.org/abs/2005.00687 |
| Graph foundation models | Graph Foundation Models: Challenges, Methods, and Open Questions (KDD 2025), https://doi.org/10.1145/3711896.3736568 |
| Cross-domain graph learning | A Survey of Cross-domain Graph Learning (2025 preprint), https://arxiv.org/abs/2503.11086 |
| Modern graph learning | Graph Learning (2025 preprint), https://arxiv.org/abs/2507.05636 |
| Heterophily | A survey on learning from graphs with heterophily (2026 volume), https://link.springer.com/article/10.1007/s11704-025-41059-z |
| Graph reasoning | When Vision Meets Graphs (September 2026 preprint), https://arxiv.org/abs/2609.03816 |

## Research agenda
1. Reproduce classical baselines on synthetic families and SNAP data.
2. Establish repeated validation/test protocols for link prediction and community recovery.
3. Compare spectral and walk embeddings, then a feature-only MLP and GCN.
4. Study heterophily, robustness to missing edges and temporal split performance.
5. Profile sparse data structures and native traversal against established implementations.

The recent survey references were checked on 2026-12-02. Preprints may change; consult their current versions. Models listed here are not all implemented.
