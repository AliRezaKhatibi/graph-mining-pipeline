"""Optional Rust CSR BFS, with a portable NetworkX reference."""
import networkx as nx
try:
    import _xvarna_graph_native as _native
except ImportError:
    _native=None

def available_backends():
    return ("networkx","rust") if _native is not None else ("networkx",)

def distances(g,source,backend="networkx"):
    if source not in g:raise ValueError("Source not in graph")
    if backend=="networkx":
        return dict(nx.single_source_shortest_path_length(g,source))
    if backend!="rust":raise ValueError("Unknown backend")
    if _native is None:raise RuntimeError("Install ./native for Rust backend")
    nodes=list(g);index={u:i for i,u in enumerate(nodes)}
    offsets=[0];neighbors=[]
    for u in nodes:
        neighbors.extend(index[v] for v in g.neighbors(u))
        offsets.append(len(neighbors))
    d=_native.bfs_distances(offsets,neighbors,index[source])
    return {u:value for u,value in zip(nodes,d) if value>=0}
