"""Link prediction and frequent subgraph baselines."""
import itertools
import networkx as nx

def link_scores(g, candidates, method="jaccard"):
    if g.is_directed() or g.is_multigraph():raise ValueError("Simple undirected graph required")
    methods={"jaccard":nx.jaccard_coefficient,"adamic_adar":nx.adamic_adar_index,
             "preferential_attachment":nx.preferential_attachment,
             "resource_allocation":nx.resource_allocation_index}
    if method not in methods:raise ValueError("Unknown score")
    return list(methods[method](g,list(candidates)))

def edge_holdout(g,fraction=.2,seed=42):
    """Random undirected holdout; no connectivity or temporal guarantee."""
    import random
    if g.is_directed() or g.is_multigraph() or nx.number_of_selfloops(g):
        raise ValueError("Simple loop-free undirected graph required")
    if not 0<fraction<1:raise ValueError("Fraction must be in (0,1)")
    rng=random.Random(seed);positive=list(g.edges());rng.shuffle(positive)
    count=int(len(positive)*fraction)
    negative=list(nx.non_edges(g));rng.shuffle(negative)
    count=min(count,len(negative))
    if count==0:raise ValueError("Not enough positive and negative examples")
    test=positive[:count];train=g.copy();train.remove_edges_from(test)
    return train,test,negative[:count]

def motif_counts(g):
    """Count induced wedges and triangles in simple undirected graphs."""
    if g.is_directed() or g.is_multigraph() or nx.number_of_selfloops(g):
        raise ValueError("Simple loop-free undirected graph required")
    triangles=sum(nx.triangles(g).values())//3
    wedges=sum(d*(d-1)//2 for _,d in g.degree())-3*triangles
    return {"triangles":triangles,"open_wedges":wedges}
