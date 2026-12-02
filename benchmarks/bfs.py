"""End-to-end BFS comparison including CSR conversion and Python bindings."""
import time,statistics,platform,json
import networkx as nx
from graphlab.native import distances,available_backends
def main():
    out=[]
    for n in (1000,5000):
        g=nx.barabasi_albert_graph(n,3,seed=42)
        reference=distances(g,0)
        for backend in available_backends():
            assert distances(g,0,backend)==reference
            samples=[]
            for _ in range(7):
                start=time.perf_counter();distances(g,0,backend);samples.append(time.perf_counter()-start)
            out.append(dict(n=n,m=g.number_of_edges(),backend=backend,median=statistics.median(samples),samples=samples))
    print(json.dumps(dict(platform=platform.platform(),results=out),indent=2))
if __name__=="__main__":main()
