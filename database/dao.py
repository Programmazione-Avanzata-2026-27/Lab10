from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.bonifico import Bonifico
from model.banca import Banca
from model.collegamento import Collegamento


class DAO:

    @staticmethod
    def get_all_filiali():
        """
        Restituisce tutte le filiali
        :return: un dizionario di tutte le filiali
        """
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""

        cursor.execute(query)

        for row in cursor:
            result[row["id"]] = Filiale(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_bonifici():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM bonifico"""  # la tabella dei bonifici

        cursor.execute(query)

        for row in cursor:
            result.append(Bonifico(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_banche():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM banca"""

        cursor.execute(query)

        for row in cursor:
            result.append(Banca(**row))

        cursor.close()
        conn.close()
        return result

    # Collegamenti V1: aggregazione per direzione (avremo entry A->B e B->A separate)
    @staticmethod
    def get_all_collegamenti_v1():
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT 
                        id_filiale_origine       AS h1,
                        id_filiale_destinazione  AS h2,
                        SUM(importo)             AS valore_totale,
                        COUNT(*)                 AS n_bonifici
                    FROM bonifico
                    GROUP BY id_filiale_origine, id_filiale_destinazione
                    """

        cursor.execute(query)

        for row in cursor:
            h1, h2 = sorted([row["h1"], row["h2"]])
            if (h1, h2) in result:
                result[h1, h2].valore_totale += row["valore_totale"]
                result[h1, h2].n_bonifici += row["n_bonifici"]
            else:
                result[h1, h2] = Collegamento(h1, h2, row["valore_totale"], row["n_bonifici"])
        cursor.close()
        conn.close()
        return result.values()

    # Collegamenti V2: aggregazione simmetrica (A<->B unite). Uso LEAST/GREATEST per rendere il grafo non orientato.
    @staticmethod
    def get_all_collegamenti_v2():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT
                        LEAST(id_filiale_origine, id_filiale_destinazione)      AS h1,
                        GREATEST(id_filiale_origine, id_filiale_destinazione)   AS h2,
                        SUM(importo)                                            AS valore_totale,
                        COUNT(*)                                                AS n_bonifici
                    FROM bonifico
                    GROUP BY h1, h2
                    """

        cursor.execute(query)

        for row in cursor:
            result.append(Collegamento(**row))

        cursor.close()
        conn.close()
        return result
