from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import duckdb
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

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

def style_excel(fichier):
    trait = Side(style="thin", color="D9D9D9")

    for feuille in fichier.sheets.values():
        feuille.sheet_view.showGridLines = False

        for colonne in feuille.columns:
            longueur = max(len(str(cellule.value)) for cellule in colonne)
            feuille.column_dimensions[colonne[0].column_letter].width = min(longueur, 60) + 5

            for cellule in colonne:
                cellule.font = Font(name="Calibri", size=11, bold=False)
                cellule.border = Border(left=trait, right=trait, top=trait, bottom=trait)
                cellule.alignment = Alignment(horizontal="center")
                if cellule.is_date:
                    cellule.number_format = "DD/MM/YYYY"

        for cellule in feuille["A"]:
            cellule.alignment = Alignment(horizontal="left")

        for cellule in feuille[1]:
            cellule.font = Font(name="Calibri", size=11, bold=True)
            cellule.fill = PatternFill("solid", fgColor="EDEDED")
