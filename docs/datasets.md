# Datasets and reproducibility

## Bundled data
The original small email-Eu-core CSV is preserved. It is not the full dataset and must not be used to claim full-dataset metrics.

## Official SNAP source
https://snap.stanford.edu/data/email-Eu-core.html lists the directed graph with 1,005 vertices, 25,571 edges and 42 departmental communities. An edge indicates at least one email from sender to recipient. Use the original downloader to retrieve the official whitespace-separated file. Cite the source and inspect its usage terms before redistributing.

```python
from src.ingest import download_snap_email_eu_core
from graphlab.graphs import read_edges
path = download_snap_email_eu_core()
G = read_edges(path, directed=True)
```

Preserve directed edges; project deliberately if using undirected-only methods. Graph node labels in graphlab's file reader are strings, including numeric-looking identifiers. Duplicate observations are aggregated as edge weights; this differs from the legacy preprocessing function, which uses NetworkX edge insertion semantics.

## Synthetic generators
Path, cycle, complete, star, complete bipartite, balanced tree, grid, Erdős–Rényi, Watts–Strogatz, Barabási–Albert, stochastic block model and DAG are available through graphlab.graphs.families. Record the seed and graph parameters. The built-in Karate Club network is useful for tiny offline demonstrations.

## External benchmark directions
Open Graph Benchmark: https://ogb.stanford.edu/ ; SNAP temporal email: https://snap.stanford.edu/data/email-Eu-core-temporal.html . These are external references, not bundled downloads. Time-aware prediction needs a chronological split and no future edges in training features.
