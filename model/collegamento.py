from dataclasses import dataclass
from model.filiale import Filiale

@dataclass
class Collegamento:
    h1: Filiale
    h2: Filiale
    valore_totale: float   # somma degli importi dei bonifici
    n_bonifici: int        # numero di bonifici tra le filiali

    def get_valore_medio(self):
        return float(self.valore_totale / self.n_bonifici) if self.n_bonifici > 0 else 0.0
