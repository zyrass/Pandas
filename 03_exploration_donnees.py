import pandas as pd
import numpy as np

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 3 : EXPLORATION INITIALE ET DIAGNOSTIC DES DONNÉES
# =====================================================================
print_separator("Chapitre 3 : Exploration Initiale de Données")
print("Avant d'analyser des données, il faut comprendre leur structure et leur distribution.")

# Générons un DataFrame plus complet
np.random.seed(42)
tailles = np.random.randint(150, 195, size=20)
poids = np.random.randint(50, 100, size=20)
genres = np.random.choice(['Homme', 'Femme'], size=20)
villes = np.random.choice(['Paris', 'Lyon', 'Marseille', None], size=20, p=[0.4, 0.3, 0.2, 0.1])

df_pop = pd.DataFrame({
    'ID': range(1001, 1021),
    'Genre': genres,
    'Taille_cm': tailles,
    'Poids_kg': poids,
    'Ville': villes
})


# --- 3.1 Aperçus rapides (head, tail, sample) ---
print_separator("3.1 Aperçus rapides des lignes")

# Label : head, tail, sample
# Description : head(n) renvoie les n premières lignes. tail(n) les n dernières. sample(n) n lignes aléatoires.

print("👉 Les 5 premières lignes du DataFrame (df.head()) :")
print(df_pop.head(5))
print()

print("👉 Les 3 dernières lignes du DataFrame (df.tail(3)) :")
print(df_pop.tail(3))
print()

print("👉 Échantillon aléatoire de 2 lignes (df.sample(2)) :")
print(df_pop.sample(2))
print()


# --- 3.2 Structure technique (shape, columns, info) ---
print_separator("3.2 Informations structurelles")

print(f"👉 Forme du DataFrame (dimensions) : {df_pop.shape} (lignes, colonnes)")
print(f"👉 Liste des colonnes : {list(df_pop.columns)}")
print("\n👉 Résumé technique complet (df.info()) :")
df_pop.info()
print()


# --- 3.3 Statistiques descriptives (describe) ---
print_separator("3.3 Statistiques descriptives")

# Label : describe
# Description : Calcule les indicateurs statistiques de base pour les colonnes numériques (moyenne, écart-type, quartiles...).

print("👉 Statistiques descriptives globales (df.describe()) :")
print(df_pop.describe())
print()

# Fonctionne aussi sur les colonnes non-numériques en renvoyant le nombre de valeurs uniques, le mode...
print("👉 Statistiques descriptives sur les colonnes catégorielles :")
print(df_pop[['Genre', 'Ville']].describe())
print()


# --- 3.4 Analyse des fréquences et valeurs uniques ---
print_separator("3.4 Comptage et valeurs uniques")

# Label : value_counts
# Description : Compte le nombre d'occurrences pour chaque modalité d'une colonne catégorielle.

print("👉 Répartition par Genre (value_counts()) :")
print(df_pop['Genre'].value_counts())
print()

print("👉 Villes uniques représentées (unique()) :")
print(df_pop['Ville'].unique())
print()

print(f"👉 Nombre de villes distinctes (excluant NaN) : {df_pop['Ville'].nunique()}")
print()
