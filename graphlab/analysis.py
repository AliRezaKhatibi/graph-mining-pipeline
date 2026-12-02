"""Graph descriptors, spectral analysis and random walks."""
import numpy as np
import networkx as nx

def summary(g):
    n=len(g)
    comps=list(nx.weakly_connected_components(g) if g.is_directed() else nx.connected_components(g))
    return dict(nodes=n,edges=g.number_of_edges(),directed=g.is_directed(),
        density=nx.density(g),components=len(comps),
        largest_component=max(map(len,comps),default=0),
        mean_degree=sum(dict(g.degree()).values())/n if n else 0,
        self_loops=nx.number_of_selfloops(g))

def centralities(g):
    if not len(g): return {}
    return {"degree":nx.degree_centrality(g),"betweenness":nx.betweenness_centrality(g),
            "closeness":nx.closeness_centrality(g),"pagerank":nx.pagerank(g)}

def laplacian_spectrum(g):
    if g.is_directed(): raise ValueError("Undirected graph required")
    a=nx.to_numpy_array(g,dtype=float)
    if not np.isfinite(a).all() or np.any(a<0): raise ValueError("Nonnegative finite weights required")
    return np.linalg.eigvalsh(np.diag(a.sum(axis=1))-a)

def transition(g):
    nodes=list(g)
    a=nx.to_numpy_array(g,nodelist=nodes,dtype=float)
    if not np.isfinite(a).all() or np.any(a<0): raise ValueError("Invalid weights")
    sums=a.sum(axis=1)
    for i in np.flatnonzero(sums==0): a[i,i]=1
    return nodes,a/a.sum(axis=1,keepdims=True) if len(nodes) else a

def random_walk(g,start,steps,seed=42):
    if steps<0: raise ValueError("Negative steps")
    nodes,p=transition(g)
    i=nodes.index(start); rng=np.random.default_rng(seed); out=[start]
    for _ in range(steps):
        i=int(rng.choice(len(nodes),p=p[i]));out.append(nodes[i])
    return out

def communities(g, seed=42):
    if g.is_directed():raise ValueError("Choose an explicit undirected projection first")
    if not len(g):return []
    if g.size(weight="weight")==0:return [{u} for u in g]
    return nx.community.louvain_communities(g,seed=seed)
