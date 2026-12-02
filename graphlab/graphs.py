"""Deterministic graph families and validated edge-list construction."""
import csv
from pathlib import Path
import math
import networkx as nx

def build_graph(edges, *, directed=False, nodes=()):
    g = nx.DiGraph() if directed else nx.Graph()
    g.add_nodes_from(nodes)
    for edge in edges:
        if len(edge) not in (2, 3):
            raise ValueError("Expected (source, target[, weight])")
        u, v = edge[:2]
        w = float(edge[2]) if len(edge)==3 else 1.0
        if not math.isfinite(w) or w < 0:
            raise ValueError("Weights must be finite and nonnegative")
        # Repeated observations accumulate; loops are retained deliberately.
        g.add_edge(u, v, weight=g.get_edge_data(u,v,{}).get("weight",0.0)+w)
    return g

def read_edges(path, *, directed=False):
    """Read comma-separated or whitespace-separated rows, optional header."""
    edges=[]
    with Path(path).open(encoding="utf-8-sig") as file:
        for line in file:
            line=line.strip()
            if not line or line.startswith("#"):
                continue
            row=next(csv.reader([line])) if "," in line else line.split()
            row=[s.strip() for s in row]
            if not edges and row[:2]==["source","target"]:
                continue
            if len(row) not in (2,3) or not all(row[:2]):
                raise ValueError("Malformed edge row")
            edges.append(row)
    return build_graph(edges,directed=directed)

def families(n=12, seed=42):
    if n < 6:
        raise ValueError("Use at least six nodes")
    k=min(4,n-1)
    if k%2:k-=1
    return {
        "path":nx.path_graph(n), "cycle":nx.cycle_graph(n),
        "complete":nx.complete_graph(n), "star":nx.star_graph(n-1),
        "bipartite":nx.complete_bipartite_graph(n//2,n-n//2),
        "tree":nx.balanced_tree(2,3), "grid":nx.grid_2d_graph(3,4),
        "erdos_renyi":nx.gnp_random_graph(n,.25,seed=seed),
        "watts_strogatz":nx.watts_strogatz_graph(n,k,.25,seed=seed),
        "barabasi_albert":nx.barabasi_albert_graph(n,2,seed=seed),
        "block_model":nx.stochastic_block_model([n//2,n-n//2],[[.7,.08],[.08,.7]],seed=seed),
        "dag":nx.DiGraph([(0,1),(0,2),(1,3),(2,3),(3,4)]),
    }
