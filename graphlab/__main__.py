import argparse,json
from .graphs import families,read_edges
from .analysis import summary
def main():
    p=argparse.ArgumentParser(description="XVARNA graph analysis")
    p.add_argument("--family",default="karate")
    p.add_argument("--edges")
    p.add_argument("--directed",action="store_true")
    args=p.parse_args()
    if args.edges:g=read_edges(args.edges,directed=args.directed)
    elif args.family=="karate":
        import networkx as nx
        g=nx.karate_club_graph()
    else:g=families()[args.family]
    print(json.dumps(summary(g),indent=2))
if __name__=="__main__":main()
