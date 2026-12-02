import numpy as np
import networkx as nx
import pytest
import pandas as pd
from graphlab.graphs import build_graph,read_edges,families
from graphlab.analysis import summary,transition,laplacian_spectrum,random_walk,communities
from graphlab.mining import edge_holdout,link_scores,motif_counts
from graphlab.native import distances,available_backends
from src.ingest import load_edge_list
from src.preprocess import df_to_graph

def test_graph_families():
    f=families()
    assert len(f)==12
    assert nx.is_tree(f["tree"]) and nx.is_directed_acyclic_graph(f["dag"])
    assert f["complete"].number_of_edges()==66
    assert summary(f["path"])["components"]==1

def test_ingestion(tmp_path):
    p=tmp_path/"edges.txt";p.write_text("0 1\n1 2\n")
    df=load_edge_list(p);assert list(df.columns)==["source","target"]
    g=read_edges(p,directed=True);assert list(g.edges)==[("0","1"),("1","2")]
    p=tmp_path/"edges.csv";p.write_text("source,target,weight\na,b,2\na,b,3\n")
    assert read_edges(p)["a"]["b"]["weight"]==5
    assert df_to_graph(pd.DataFrame({"source":[1],"target":[2],"weight":[.4]}))[1][2]["weight"]==.4
    with pytest.raises(ValueError):build_graph([(0,1,-1)])

def test_spectrum_walk():
    g=nx.disjoint_union(nx.path_graph(3),nx.empty_graph(1))
    assert np.count_nonzero(np.isclose(laplacian_spectrum(g),0,atol=1e-10))==2
    nodes,p=transition(g);assert np.allclose(p.sum(1),1)
    assert random_walk(g,3,5)==[3]*6
    assert sum(map(len,communities(g)))==len(g)

def test_mining():
    g=nx.karate_club_graph()
    train,pos,neg=edge_holdout(g)
    assert all(not train.has_edge(*e) for e in pos+neg)
    assert all(not g.has_edge(*e) for e in neg)
    assert len(link_scores(train,pos+neg))==len(pos)+len(neg)
    assert motif_counts(nx.complete_graph(4))=={"triangles":4,"open_wedges":0}

def test_native():
    if "rust" not in available_backends():pytest.skip("Optional native extension unavailable")
    for g in [nx.path_graph(100),nx.DiGraph([(0,1),(2,1)]),nx.disjoint_union(nx.path_graph(3),nx.empty_graph(2))]:
        for u in g:assert distances(g,u,"rust")==distances(g,u)

def test_gcn():
    torch=pytest.importorskip("torch")
    from graphlab.gnn import GCN,normalize_adjacency
    a=normalize_adjacency(torch.tensor([[0.,1.],[1.,0.]]))
    model=GCN(2,4,2);x=torch.eye(2);y=model(x,a)
    assert y.shape==(2,2)
    y.square().sum().backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
