"""Generate a small reproducible graph-analysis report."""
import json
import networkx as nx
from graphlab.analysis import summary,centralities,communities
from graphlab.mining import motif_counts
def main():
    g=nx.karate_club_graph()
    ranks={k:sorted(v.items(),key=lambda item:-item[1])[:5] for k,v in centralities(g).items()}
    report={"summary":summary(g),"top_centrality":ranks,"motifs":motif_counts(g),
            "communities":[sorted(p) for p in communities(g)]}
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
