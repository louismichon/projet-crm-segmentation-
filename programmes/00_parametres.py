# =============================================================================
#                           00_parametres.py  
# -----------------------------------------------------------------------------
#  Ce fichier est exécuté en tête de CHAQUE notebook avec la commande :
#
#        %run 00_parametres.py
#
# 
#    1. il charge les bibliothèques (les « procédures » Python) ;
#    2. il définit les répertoires du projet (équivalent du LIBNAME) ;
#    3. il définit la période d'analyse (équivalent des %LET) ;
#    4. il fournit une petite fonction tab_freq() qui imite PROC FREQ.
# =============================================================================

# --- 1. Bibliothèques --------------------------------------------------------
from pathlib import Path           # manipulation des chemins de fichiers
import pandas as pd                # tables de données 
import numpy as np                 # calcul numérique
import matplotlib.pyplot as plt    # graphiques
import duckdb                      # SQL sur les tables pandas

# --- 2. Répertoires du projet (≈ LIBNAME donnees "...") ---------------------
#  Les chemins sont calculés automatiquement à partir de l'emplacement de ce
#  fichier : le projet fonctionne donc quel que soit l'endroit où le dossier
#  est situé (clé USB, Bureau, OneDrive...). Aucun chemin à modifier.
RACINE    = Path(__file__).resolve().parent.parent   # dossier source
DONNEES   = RACINE / "donnees"                       # ≈ libname donnees
RESULTATS = RACINE / "resultats"                     # ≈ &chemin_export_result
RESULTATS.mkdir(exist_ok=True)                       # crée le dossier si absent

# --- 3. Période d'analyse  ---------
DEBUT_PERIODE = pd.Timestamp("2022-01-01")   
FIN_PERIODE   = pd.Timestamp("2024-01-01")   

# --- 4. Options d'affichage ---------------------------------------------------
pd.set_option("display.max_columns", 60)     # afficher toutes les colonnes
pd.set_option("display.max_rows", 120)       # afficher jusqu'à 120 lignes
pd.set_option("display.width", 200)

# --- 5. Boîte à outils ---------------------------------------------------------
def tab_freq(serie, trier_par_modalite=True):
    """Équivalent de PROC FREQ ... TABLE variable;

    Renvoie un tableau avec, pour chaque modalité : la fréquence, le
    pourcentage, la fréquence cumulée et le pourcentage cumulé.
    Contrairement à SAS, les valeurs manquantes (NaN) apparaissent comme
    une modalité à part entière : on les voit tout de suite.
    """
    freq = serie.value_counts(dropna=False)
    if trier_par_modalite:
        freq = freq.sort_index()
    resultat = pd.DataFrame({
        "Fréquence": freq,
        "Pourcentage": (100 * freq / freq.sum()).round(2),
    })
    resultat["Fréquence cumulée"] = resultat["Fréquence"].cumsum()
    resultat["Pct cumulé"] = (100 * freq.cumsum() / freq.sum()).round(2)
    return resultat

print("Paramètres chargés")
print("  Dossier projet :", RACINE)
print("  Période d'analyse : du", DEBUT_PERIODE.date(), "au", FIN_PERIODE.date(), "(exclu)")
