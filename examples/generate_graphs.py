"""Export twelve deterministic synthetic graph families as GraphML."""
from pathlib import Path
import networkx as nx
from graphlab.graphs import families
def main():
    out=Path("data/generated");out.mkdir(parents=True,exist_ok=True)
    for name,g in families(seed=42).items():
        nx.write_graphml(g,out/f"{name}.graphml")
        print(name,len(g),g.number_of_edges())
if __name__=="__main__":main()
