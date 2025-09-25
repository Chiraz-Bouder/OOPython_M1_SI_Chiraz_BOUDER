from matplotlib import pyplot as plt
import networkx as nx


def  ajouter_noeud(noeud, G) :
    """
    Ajouter un noeud a un graphe 

    Parameters : 
    --------------------
    node : string
           le noeud a ajouter 
           
    """ 
    if noeud not in G.nodes:
        G.add_node(noeud)
    return G

        

