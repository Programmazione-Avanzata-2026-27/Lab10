from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        self._nodes = DAO.get_all_filiali()  # dizionario di Filiali

        # lista di Collegamenti aggregati con valore_totale, n_bonifici, valore_medio
        # self._edges = DAO.get_all_collegamenti_v1() # aggregazione usando Python ***
        self._edges = DAO.get_all_collegamenti_v2()  # aggregazione usando SQL ***

        self.G.add_nodes_from(self._nodes.values())  # Aggiunge tutti i nodi disponibili

        for edge in self._edges:  # un edge è un collegamento
            w = edge.get_valore_medio()  # peso = importo medio per bonifico
            h1_object = self._nodes[edge.h1]
            h2_object = self._nodes[edge.h2]
            if w >= threshold:
                self.G.add_edge(h1_object, h2_object, weight=w)
                print("Edge Aggiunto", edge)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
