from matplotlib import pyplot as plt
import networkx as nx
from utils import display_graph_from_dict, build_graph_from_dict, display_nx_graph
from graph import ajouter_noeud

d = {
    "A": ["B"],
    "B": [],
    "C": ["A", "B"],
    "D": ["C"],
    "E": ["C", "D"],
    }

display_graph_from_dict(d)

G = build_graph_from_dict(d)

G2 = ajouter_noeud("N", G)

display_nx_graph(G2)


