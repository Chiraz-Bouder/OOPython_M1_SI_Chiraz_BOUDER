from matplotlib import pyplot as plt
import networkx as nx


def ajouter_noeud(G,noeud):

    if noeud not in G : 
        G.append(noeud)

def ajouter_arete(G,noeud1,noeud2):

    if (noeud1 and noeud2 ) not in G :
        '''raise ValueError(f"Un des noeuds {noeud1}, {noeud2} n'existe pas dans le graphe.")'''
    elif noeud2 not in G[noeud1]:
        G[noeud1].append(noeud2)
    elif noeud1 not in G[noeud2]:
        G[noeud2].append(noeud1)
    

        

