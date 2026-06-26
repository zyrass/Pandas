import pandas as pd
import numpy as np

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 4 : SÉLECTION, INDEXATION ET FILTRAGE DE DONNÉES
# =====================================================================
print_separator("Chapitre 4 : Sélection et Filtrage de Données")
print("Extraire des sous-ensembles spécifiques est crucial pour toute analyse.")

# DataFrame d'exemple
donnees = {
    'Nom': ['Antoine', 'Béatrice', 'Charles', 'Delphine', 'Émile'],
    'Âge': [23, 35, 41, 19, 52],
    'Score': [78, 92, 64, 85, 90],
    'Ville': ['Paris', 'Lyon', 'Marseille', 'Lyon', 'Paris']
}
df = pd.DataFrame(donnees, index=['A', 'B', 'C', 'D', 'E'])
print("\n👉 DataFrame de base (avec index de lignes A, B, C, D, E) :")
print(df)


# --- 4.1 Sélection de Colonnes ---
print_separator("4.1 Sélection simple de colonnes")

# Une colonne renvoie une Series
print("👉 Sélection d'une seule colonne (df['Nom']) - Renvoie une Series :")
print(df['Nom'])
print()

# Plusieurs colonnes renvoient un DataFrame
print("👉 Sélection de plusieurs colonnes (df[['Nom', 'Score']]) - Renvoie un DataFrame :")
print(df[['Nom', 'Score']])
print()


# --- 4.2 Indexation avec .loc et .iloc ---
print_separator("4.2 Indexation par Labels (.loc) et Positions (.iloc)")

# Label : loc vs iloc
# Description :
# - df.loc[ligne, colonne] s'appuie sur le nom (label) des lignes et des colonnes.
# - df.iloc[ligne, colonne] s'appuie sur les indices numériques entiers (0 à N-1).

print("👉 Sélection de la ligne 'B' avec .loc (par label) :")
print(df.loc['B'])
print()

print("👉 Sélection de la ligne à la position 1 (2ème ligne) avec .iloc (par index) :")
print(df.iloc[1])
print()

print("👉 Sélection combinée : Ligne 'C', Colonnes 'Nom' et 'Score' avec .loc :")
print(df.loc['C', ['Nom', 'Score']])
print()

print("👉 Sélection combinée : Lignes 1 à 3 (exclue), Colonnes 0 et 2 avec .iloc :")
print(df.iloc[1:3, [0, 2]])
print()


# --- 4.3 Filtrage Booléen (Masques Logiques) ---
print_separator("4.3 Filtrage Booléen (Sélection par condition)")

# Label : Filtrage Booléen
# Description : Permet de filtrer les lignes selon une ou plusieurs conditions booléennes.

# Condition unique : Âge supérieur ou égal à 30
masque_age = df['Âge'] >= 30
print("👉 Masque booléen obtenu (df['Âge'] >= 30) :")
print(masque_age)
print()

print("👉 Lignes répondant à la condition :")
print(df[masque_age])
print()

# Conditions multiples
# Attention : Utiliser les opérateurs bitwise (& pour AND, | pour OR, ~ pour NOT) et parenthéser chaque condition.
print("👉 Filtrage : Score > 80 ET Ville est 'Lyon' :")
print(df[(df['Score'] > 80) & (df['Ville'] == 'Lyon')])
print()

print("👉 Filtrage : Score > 85 OU Ville est 'Marseille' :")
print(df[(df['Score'] > 85) | (df['Ville'] == 'Marseille')])
print()

# Utilisation de .isin() pour filtrer sur plusieurs valeurs possibles
print("👉 Filtrage avec .isin() : Habite à Paris ou Marseille :")
print(df[df['Ville'].isin(['Paris', 'Marseille'])])
print()
