import textwrap
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BLEU = "#1F4E9A"
JAUNE = "#FFC000"

CADRES = {
    "ACTIVITÉ (clients avec commande)": {"gauche": 0.01, "bas": 0.345, "hauteur": 0.56},
    "DESCRIPTION (tous les clients)": {"gauche": 0.51, "bas": 0.345, "hauteur": 0.56},
    "CONTACT (tous les clients)": {"gauche": 0.01, "bas": 0.01, "hauteur": 0.32},
    "RÉSULTATS (clients avec commande)": {"gauche": 0.51, "bas": 0.01, "hauteur": 0.32}
}

VARIABLES = {
    "Récence": {"gauche": 0.03, "bas": 0.72, "hauteur": 0.13},
    "Fréquence": {"gauche": 0.03, "bas": 0.545, "hauteur": 0.13},
    "Montant": {"gauche": 0.03, "bas": 0.37, "hauteur": 0.13},
    "Newsletter": {"gauche": 0.03, "bas": 0.17, "hauteur": 0.10},
    "Parrainage": {"gauche": 0.03, "bas": 0.03, "hauteur": 0.10},
    "Genre": {"gauche": 0.53, "bas": 0.72, "hauteur": 0.13},
    "Âge": {"gauche": 0.53, "bas": 0.545, "hauteur": 0.13},
    "Ancienneté": {"gauche": 0.53, "bas": 0.37, "hauteur": 0.13}
}

LIGNES_TOTAUX = [
    "Total : commandes en 2021",
    "Total : commandes en 2022",
    "Total : commandes sur 2 ans",
    "Total : chiffre d'affaires en 2021 (en €)",
    "Total : chiffre d'affaires en 2022 (en €)",
    "Total : chiffre d'affaires sur 2 ans (en €)"
]

LIGNES_MOYENNES = [
    "Moyenne : récence (en mois)",
    "Moyenne : fréquence (en commandes)",
    "Moyenne : montant (en €)",
    "Moyenne : chiffre d'affaires (en €)"
]


def ecrire_nombre(nombre):
    if pd.isna(nombre):
        return "-"
    return f"{nombre:,.10g}".replace(",", " ").replace(".", ",")


def calculer_pourcentage(partie, total):
    return (100 * partie / total).round(1)


def preparer_variables(df_segments):
    df_variables = df_segments[["nom_segment", "Genre"]].copy()

    df_variables["Récence"] = pd.cut(
        df_segments["recence"],
        bins=[0, 3, 6, 9, 12, 18, 24],
        labels=["1 à 3 mois", "4 à 6 mois", "7 à 9 mois", "10 à 12 mois", "13 à 18 mois", "19 à 24 mois"]
    )
    df_variables["Fréquence"] = pd.cut(
        df_segments["frequence"],
        bins=[0, 1, 2, 3, 5, 100],
        labels=["1 fois", "2 fois", "3 fois", "4 à 5 fois", "6 fois et plus"]
    )
    df_variables["Montant"] = pd.cut(
        df_segments["montant"],
        bins=[0, 25, 50, 75, 100, 200, 100000],
        labels=["Moins de 25 €", "25 à 50 €", "50 à 75 €", "75 à 100 €", "100 à 200 €", "200 € et plus"],
        right=False
    )
    df_variables["Newsletter"] = df_segments["inscrit_NL"].map({"1": "Inscrit", "0": "Non inscrit"})
    df_variables["Parrainage"] = df_segments["A_ete_parraine"].map({"OUI": "Oui", "NON": "Non", "NR": "Non renseigné"})
    df_variables["Âge"] = df_segments["tranche_age"]
    df_variables["Ancienneté"] = df_segments["tranche_anciennete"]

    return df_variables


def comparer_segment_population(df_variables, variable, segment):
    clients_population = df_variables[variable].value_counts().sort_index()

    df_segment = df_variables[df_variables["nom_segment"] == segment]
    clients_segment = df_segment[variable].value_counts().reindex(clients_population.index, fill_value=0)

    return pd.DataFrame({
        "Segment": clients_segment,
        "% segment": calculer_pourcentage(clients_segment, clients_segment.sum()),
        "Population": clients_population,
        "% population": calculer_pourcentage(clients_population, clients_population.sum())
    })


def dessiner_tableau(page, df_tableau, gauche, bas, largeur, hauteur, taille_texte):
    zone = page.add_axes([gauche, bas, largeur, hauteur])
    zone.axis("off")
    tableau = zone.table(
        cellText=df_tableau.map(ecrire_nombre).values,
        rowLabels=df_tableau.index,
        colLabels=df_tableau.columns,
        cellLoc="center",
        bbox=[0, 0, 1, 1]
    )
    tableau.auto_set_font_size(False)
    tableau.set_fontsize(taille_texte)


def dessiner_graphique(page, df_tableau, titre, gauche, bas, largeur, hauteur):
    zone = page.add_axes([gauche, bas, largeur, hauteur])
    df_pourcentages = df_tableau[["% segment", "% population"]].fillna(0)
    df_pourcentages.plot(kind="bar", ax=zone, color=[JAUNE, BLEU], width=0.9, legend=False)

    for barres in zone.containers:
        zone.bar_label(barres, fmt="%.0f%%", fontsize=6.5)

    noms_barres = [textwrap.fill(nom, 9) for nom in df_pourcentages.index]
    zone.set_xticklabels(noms_barres, rotation=0, fontsize=7)
    zone.set_title(titre, fontsize=10, fontweight="bold")
    zone.set_xlabel("")
    zone.set_ylim(0, 115)
    zone.set_yticks([])


def dessiner_en_tete(page, segment, df_synthese):
    synthese = df_synthese.loc[segment]
    effectif = synthese["Nombre de clients"]
    part_population = round(100 * effectif / df_synthese["Nombre de clients"].sum(), 1)

    page.text(0.02, 0.968, segment, fontsize=20, fontweight="bold", color=BLEU)

    informations = [
        ("Effectif", ecrire_nombre(effectif), 0.02),
        ("Part de la population", ecrire_nombre(part_population) + "%", 0.12),
        ("Priorité", synthese["Priorité"], 0.27),
        ("Objectif", synthese["Objectif"], 0.38),
        ("Action", synthese["Action proposée"], 0.62)
    ]
    for nom, valeur, gauche in informations:
        page.text(gauche, 0.943, nom, fontsize=10, color="grey")
        page.text(gauche, 0.921, valeur, fontsize=13)

    couleurs = [plt.Rectangle((0, 0), 1, 1, color=JAUNE), plt.Rectangle((0, 0), 1, 1, color=BLEU)]
    page.legend(couleurs, ["Segment", "Population"], loc="upper right", bbox_to_anchor=(0.985, 0.993), ncols=2, fontsize=11, frameon=False)


def dessiner_cadres(page):
    for titre, place in CADRES.items():
        cadre = plt.Rectangle((place["gauche"], place["bas"]), 0.48, place["hauteur"], fill=False, edgecolor=BLEU, linewidth=2)
        page.add_artist(cadre)

        milieu = place["gauche"] + 0.24
        haut = place["bas"] + place["hauteur"] - 0.022
        page.text(milieu, haut, titre, fontsize=14, fontweight="bold", color=BLEU, ha="center")


def dessiner_variables(page, segment, df_variables):
    for variable, place in VARIABLES.items():
        df_tableau = comparer_segment_population(df_variables, variable, segment)
        dessiner_graphique(page, df_tableau, variable, place["gauche"], place["bas"] + 0.01, 0.21, place["hauteur"] - 0.02)
        dessiner_tableau(page, df_tableau, place["gauche"] + 0.28, place["bas"], 0.17, place["hauteur"], taille_texte=7.5)


def dessiner_resultats(page, segment, df_comportement):
    df_totaux = pd.DataFrame({
        "Segment": df_comportement.loc[LIGNES_TOTAUX, segment],
        "% segment": calculer_pourcentage(df_comportement.loc[LIGNES_TOTAUX, segment], df_comportement.loc[LIGNES_TOTAUX, "Total"]),
        "Population": df_comportement.loc[LIGNES_TOTAUX, "Total"],
        "% population": 100
    })
    df_moyennes = pd.DataFrame({
        "Segment": df_comportement.loc[LIGNES_MOYENNES, segment],
        "Population": df_comportement.loc[LIGNES_MOYENNES, "Total"]
    })

    dessiner_tableau(page, df_totaux, 0.70, 0.135, 0.28, 0.145, taille_texte=9)
    dessiner_tableau(page, df_moyennes, 0.70, 0.02, 0.28, 0.10, taille_texte=9)


def fiches_segments_pdf(chemin, df_segments_enrichi, stat_df_comportement_tr, stat_df_profil_tr, df_synthese):
    df_variables = preparer_variables(df_segments_enrichi)
    df_comportement = stat_df_comportement_tr.reindex(columns=stat_df_profil_tr.columns)

    with PdfPages(chemin) as pdf:
        for segment in df_synthese.index:
            page = plt.figure(figsize=(17, 12))

            dessiner_en_tete(page, segment, df_synthese)
            dessiner_cadres(page)
            dessiner_variables(page, segment, df_variables)
            dessiner_resultats(page, segment, df_comportement)

            pdf.savefig(page)
            plt.close(page)