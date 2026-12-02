<div align="center">

<img src="assets/banner.svg" alt="XVARNA Graph Mining Lab" width="100%">

[![Graph Lab CI](https://github.com/AliRezaKhatibi/graph-mining-pipeline/actions/workflows/graph-ci.yml/badge.svg)](https://github.com/AliRezaKhatibi/graph-mining-pipeline/actions/workflows/graph-ci.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-064B3B)
![Rust](https://img.shields.io/badge/Rust-CSR%20BFS-D4AF37)
![PyTorch](https://img.shields.io/badge/PyTorch-GCN-087F5B)
![Notebooks](https://img.shields.io/badge/New%20notebooks-16-927024)

**A reproducible journey from graph theory to graph mining and graph neural networks.**

[Start learning](#learning-roadmap) · [Graph explorer](docs/index.html) · [Architecture](docs/architecture.md) · [Research](docs/research.md) · [Datasets](docs/datasets.md)

</div>

## Overview

XVARNA Graph Mining Lab builds on the original SNAP email-network pipeline. It retains the historical notebook, sample data, Streamlit application, and standalone HTML visualizations while adding a modular numerical and learning toolkit.

<img src="assets/graph-atlas.svg" width="100%" alt="Illustrated atlas of nine graph families">

## Learning roadmap

Begin with notebook 01 and move through the numbered sequence. Each new notebook includes mathematical context, executable code, a visualization, and practice questions.

| Track | Notebook | Concept |
|---|---|---|
| Foundations | [01 Graph fundamentals](notebooks/01_graph_fundamentals.ipynb) | Nodes, edges, degree, handshake lemma |
| Foundations | [02 Graph families](notebooks/02_graph_families.ipynb) | Twelve structural and random families |
| Foundations | [03 Matrix representations](notebooks/03_matrix_representations.ipynb) | Adjacency, incidence, Laplacian |
| Algorithms | [04 Traversal and paths](notebooks/04_traversal_paths.ipynb) | BFS, DFS, shortest routes |
| Algorithms | [05 Connectivity and trees](notebooks/05_connectivity_trees.ipynb) | Components, bridges, MST |
| Mining | [06 Centrality](notebooks/06_centrality.ipynb) | Degree, closeness, betweenness, PageRank |
| Mining | [07 Random networks](notebooks/07_random_networks.ipynb) | ER, WS, BA |
| Mining | [08 Random walks](notebooks/08_random_walks_pagerank.ipynb) | Markov transitions and PageRank |
| Mining | [09 Communities](notebooks/09_community_detection.ipynb) | Louvain, modularity, NMI |
| Advanced theory | [10 Spectral theory](notebooks/10_spectral_graph_theory.ipynb) | Eigenvalues, connectivity |
| Mining | [11 Motifs](notebooks/11_motifs_subgraphs.ipynb) | Triangles, open wedges |
| ML | [12 Link prediction](notebooks/12_link_prediction.ipynb) | Train-graph-only features and evaluation |
| ML | [13 Embeddings](notebooks/13_embeddings.ipynb) | Spectral node embedding |
| Deep learning | [14 GCN](notebooks/14_gcn.ipynb) | Dense PyTorch graph convolution |
| Applications | [15 SNAP case study](notebooks/15_email_case_study.ipynb) | Directed communication network |
| Algorithms | [16 Coloring and matching](notebooks/16_graph_coloring_matching.ipynb) | Greedy coloring, bipartite matching |

Read the companion [graph theory reference](docs/theory.md), [mining methodology](docs/mining.md), and [deep learning guide](docs/deep-learning.md).

<img src="assets/bfs-animation.svg" alt="Animated breadth-first discovery layers" width="100%">

## Interactive Graph Science Explorer

Open [docs/index.html](docs/index.html) from a local clone, keeping the CSS and JavaScript files together. No server, CDN, or Python installation is needed for the browser lab. GitHub's file viewer does not execute HTML.

Explore ten configurable graph families, edit edges, choose a source node, animate BFS or DFS, inspect adjacency matrices and degree histograms, change playback speed, switch dark/light themes, and export JSON. All metrics update when the graph changes.

Online hosting: enable **GitHub Actions** as the source in repository Settings → Pages, then run [Deploy Graph Explorer](https://github.com/AliRezaKhatibi/graph-mining-pipeline/actions/workflows/pages.yml). The expected URL is https://alirezakhatibi.github.io/graph-mining-pipeline/ after successful deployment. This URL is not asserted live until the workflow succeeds.

## Install

Python 3.10+ is required for the Python package. Create and activate a virtual environment on your platform, then run:

```bash
git clone https://github.com/AliRezaKhatibi/graph-mining-pipeline.git
cd graph-mining-pipeline
python -m pip install -e ".[learn]"
python -m pytest
jupyter lab
```

Optional features:

```bash
python -m pip install -e ".[deep]"       # PyTorch GCN
python -m pip install -e ".[visual]"     # Plotly / Streamlit
python -m pip install -e ".[embeddings]" # legacy Node2Vec and python-louvain
python -m pip install ./native           # optional Rust toolchain required
```

This is a source-installable development project, not a published PyPI release.

## Quick start

```python
from graphlab.graphs import families, read_edges
from graphlab.analysis import summary, centralities, laplacian_spectrum
from graphlab.native import distances, available_backends

G = families(n=12, seed=42)["watts_strogatz"]
print(summary(G))
print(centralities(G))
print(laplacian_spectrum(G))
print(distances(G, 0))
print(available_backends())
```

```bash
python -m graphlab --family star
python -m graphlab --edges data/raw/email-Eu-core-sample.csv --directed
streamlit run streamlit_app.py
```

## Architecture

```mermaid
flowchart TD
    A[Raw edge lists or synthetic graph generators] --> B[Graph construction and validation]
    B --> C[NetworkX graph]
    C --> D[Structural analytics and spectral analysis]
    C --> E[Mining and link prediction]
    C --> F[CSR traversal]
    F --> G[NetworkX or optional Rust BFS]
    C --> H[PyTorch GCN]
    D --> I[Reports and notebooks]
    E --> I
    G --> I
    H --> I
    J[Independent static browser graph engine] --> K[Interactive explorer]
```

The optional Rust kernel validates CSR indices and uses a queue for O(n+m) unweighted BFS; it supports directed and disconnected graphs. It is not a general GPU accelerator. The Python wrapper converts graph data to CSR for each call; performance depends on this overhead.

```bash
cargo test --manifest-path native/Cargo.toml
python benchmarks/bfs.py
```

The benchmark asserts backend parity before timing and reports raw samples and medians. No numerical speedup is claimed without measurements.

## Real-world data

The original bundled CSV is a tiny sample. The official [SNAP email-Eu-core](https://snap.stanford.edu/data/email-Eu-core.html) graph is directed, with 1,005 nodes, 25,571 edges and 42 departmental communities. Download it separately:

```python
from src.ingest import download_snap_email_eu_core
from graphlab.graphs import read_edges
G = read_edges(download_snap_email_eu_core(), directed=True)
```

The sample and full data must not be conflated. See [dataset policy](docs/datasets.md).

## Research and engineering

The [research reading map](docs/research.md) covers PageRank, Louvain, Leiden, DeepWalk, Node2Vec, GCN, GraphSAGE, GAT, graph foundation models and recent 2025–2026 surveys. The implemented GCN is an educational dense baseline; GraphSAGE, GAT, graph transformers and full foundation-model training are reading directions rather than implemented methods.

## Project structure

```text
graphlab/        New graph construction, analytics, mining and GCN API
src/             Preserved and corrected original pipeline
native/          Optional Rust CSR traversal and Python bindings
notebooks/       Sixteen new learning labs and original notebook
assets/          SVG banner, graph atlas and traversal animation
docs/            Mathematical guides and browser explorer
benchmarks/      Reproducible BFS comparison
tests/           Python, notebook, Rust parity and browser tests
data/raw/        Original small email sample
```

## Development status

Version 0.1.0 is a development milestone. CI validates mathematical examples, notebook code cells, native parity, PyTorch gradients and browser behavior. See Actions for actual run results. Full-dataset experiments, measured accelerator comparisons, and additional production-scale GNNs remain future work.

Developed by **XVARNA**.
