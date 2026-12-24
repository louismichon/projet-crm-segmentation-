from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import duckdb

RACINE = Path(__file__).resolve().parent.parent
DONNEES = RACINE / "donnees"
RESULTATS = RACINE / "resultats"
RESULTATS.mkdir(exist_ok=True)

DEBUT_PERIODE = pd.Timestamp("2021-01-01")
FIN_PERIODE = pd.Timestamp("2023-01-01")

pd.set_option("display.max_columns", 60)
pd.set_option("display.max_rows", 120)
pd.set_option("display.width", 200)

def tab_freq(serie, trier_par_modalite=True):
    freq = serie.value_counts(dropna=False)
    if trier_par_modalite:
        freq = freq.sort_index()
    resultat = pd.DataFrame({
        "Fréquence": freq,
        "Pourcentage": (100 * freq / freq.sum()).round(2),
    })
    resultat["Fréquence cumulée"] = resultat["Fréquence"].cumsum()
    resultat["Pourcentage cumulé"] = (100 * freq.cumsum() / freq.sum()).round(2)
    return resultat

print("Paramètres chargés")
print("Dossier projet :", RACINE)
print("Période d'analyse : du", DEBUT_PERIODE.date(), "au", FIN_PERIODE.date(), "(exclu)")
