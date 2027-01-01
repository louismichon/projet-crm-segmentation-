<img src="assets/banner_segmentation.svg" alt="Segmentation CRM" width="100%">

## 01 · Objectif du projet

Les habitudes d'achat varient beaucoup d'un client à l'autre, et d'une année à l'autre. Ce projet aide une entreprise e-commerce à mieux connaître ses clients et à leur proposer la bonne action. Il récupère les commandes de 2021 et 2022, les nettoie, les analyse, puis regroupe les clients en 10 segments selon trois indicateurs : la récence, la fréquence et le montant. Chaque segment est ensuite décrit, avec une priorité, un objectif et une action. La segmentation est réalisée au 1er janvier 2023.

## 02 · Étapes du projet

<table>
<tr>
<td width="33%" valign="top">

### 🔍 L'exploration
Contrôle les données, corrige les anomalies et enregistre les bases nettoyées.

</td>
<td width="33%" valign="top">

### 📊 L'analyse
Décrit le profil des clients et l'évolution des commandes sur deux ans.

</td>
<td width="33%" valign="top">

### 🧮 Les indicateurs
Calculent la récence, la fréquence et le montant de chaque client.

</td>
</tr>
<tr>
<td valign="top">

### 🧩 La segmentation
Croise les trois indicateurs et regroupe les clients en 10 segments.

</td>
<td valign="top">

### 👥 La description
Compare les clients de chaque segment et propose une action adaptée.

</td>
<td valign="top">

### 🔁 Le backtest
Vérifie que les segments restent fiables d'une année à l'autre.

</td>
</tr>
</table>

## 03 · Installation du projet

### Prérequis

| Outil | Lien à suivre | Rôle dans le projet |
| :--- | :--- | :--- |
| 🐙 Git | [Git](https://git-scm.com/downloads) | Télécharger le projet |
| 📦 uv | [uv](https://docs.astral.sh/uv/getting-started/installation/) | Installer Python et les bibliothèques |

### Installer le projet

```sh
git clone https://github.com/louismichon/projet-crm-segmentation-.git ; cd projet-crm-segmentation- ; uv sync ; code .
```

### Lancer le projet

Ouvrir le dossier `programmes/`, puis exécuter les notebooks dans l'ordre, de `01-Exploration.ipynb` à `06-Backtest.ipynb`.


## 04 · Fonctionnement du projet

### Données

Les données proviennent de deux fichiers CSV fournis pour le projet. Le fichier `clients.csv` décrit le profil de 5 096 clients, avec des comptes créés du 19 février 2013 au 26 décembre 2022. Le fichier `commandes.csv` décrit le détail de 11 242 commandes, avec des achats passés du 1er janvier 2021 au 31 décembre 2022.

### Pipeline

<img src="assets/pipeline_segmentation.svg" alt="Pipeline du projet" width="100%">

### Structure

```
├── assets/
├── donnees/
│   ├── clients.csv
│   └── commandes.csv
├── presentation/
│   ├── LM_BM_LR_Projet_Segmentation_CRM_vf.pdf
│   └── LM_BM_LR_Projet_Segmentation_CRM_vf.pptx
├── programmes/
│   ├── 00-1-Parametres.py
│   ├── 00-2-Fiches.py
│   ├── 01-Exploration.ipynb
│   ├── 02-Analyse_descriptive.ipynb
│   ├── 03-Indicateurs.ipynb
│   ├── 04-Segmentation.ipynb
│   ├── 05-Description.ipynb
│   └── 06-Backtest.ipynb
├── resultats/
│   ├── LM_BM_LR_1_Exploration.xlsx
│   ├── LM_BM_LR_2_Analyse_descriptive.xlsx
│   ├── LM_BM_LR_3_Indicateurs.xlsx
│   ├── LM_BM_LR_4_Segmentation.xlsx
│   ├── LM_BM_LR_5_Description.xlsx
│   ├── LM_BM_LR_5_Fiches_segments.pdf
│   └── LM_BM_LR_6_Backtest.xlsx
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

<br>

---

<div align="center">

**Louis MICHON** · **Balal MUHAMMAD** · **Lyna ROUMANE**

</div>
