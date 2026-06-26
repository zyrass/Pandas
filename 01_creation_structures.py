import pandas as pd
import numpy as np

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 1 : CRÉATION DE STRUCTURES DE DONNÉES PANDAS (SERIES ET DATAFRAMES)
# =====================================================================
print_separator("Chapitre 1 : Création de Structures Pandas")
print("Pandas repose sur deux structures de données clés : les Series et les DataFrames.")

# --- 1.1 Création d'une Series ---
print_separator("1.1 Création d'une Series (pd.Series)")

# Une Series est un tableau unidimensionnel étiqueté capable de contenir tout type de données.
# Signature : pd.Series(data=None, index=None, dtype=None, name=None)
# Label : pd.Series

# Création simple avec indexation par défaut (0, 1, 2...)
s1 = pd.Series([10, 20, 30, 40])
print("👉 Series avec index par défaut :")
print(s1)
print()

# Création avec index personnalisé
s2 = pd.Series([100, 200, 300], index=['janvier', 'février', 'mars'], name="Ventes")
print("👉 Series avec index personnalisé et nom :")
print(s2)
print(f"Index de s2 : {s2.index}")
print(f"Valeurs de s2 : {s2.values}\n")


# --- 1.2 Création d'un DataFrame ---
print_separator("1.2 Création d'un DataFrame (pd.DataFrame)")

# Un DataFrame est une structure bidimensionnelle de données tabulaires (lignes et colonnes).
# Signature : pd.DataFrame(data=None, index=None, columns=None, dtype=None)
# Label : pd.DataFrame

# A) Création à partir d'un dictionnaire de listes (le plus fréquent)
donnees_dict = {
    'Produit': ['Pomme', 'Banane', 'Fraise', 'Kiwi'],
    'Prix_HT': [1.2, 0.8, 3.5, 2.1],
    'Stock': [150, 220, 80, 110],
    'En_Vente': [True, True, False, True]
}
df1 = pd.DataFrame(donnees_dict)
print("👉 DataFrame créé depuis un dictionnaire de listes :")
print(df1)
print()

# B) Création à partir d'une liste de listes (avec spécification des colonnes et index)
donnees_listes = [
    ['Paris', 2148000, 105.4],
    ['Marseille', 861000, 240.6],
    ['Lyon', 515000, 47.9]
]
colonnes = ['Ville', 'Population', 'Superficie_km2']
df2 = pd.DataFrame(donnees_listes, columns=colonnes, index=['id_1', 'id_2', 'id_3'])
print("👉 DataFrame créé depuis une liste de listes avec index personnalisé :")
print(df2)
print()


# --- 1.3 Attributs de base du DataFrame ---
print_separator("1.3 Propriétés et attributs essentiels")

print(f"👉 Forme de df1 (shape) : {df1.shape}  (4 lignes, 4 colonnes)")
print(f"👉 Index des lignes (index) : {df1.index}")
print(f"👉 Index des colonnes (columns) : {df1.columns}")
print(f"👉 Types des colonnes (dtypes) :\n{df1.dtypes}")
print(f"👉 Représentation NumPy (values) :\n{df1.values}")
print()
