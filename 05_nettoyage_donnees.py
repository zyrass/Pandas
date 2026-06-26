import pandas as pd
import numpy as np

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 5 : NETTOYAGE DES DONNÉES (NaN, DUPLICATES, TYPES)
# =====================================================================
print_separator("Chapitre 5 : Nettoyage de Données")
print("Les données réelles sont souvent sales. Nettoyer est l'une des étapes les plus chronophages.")

# DataFrame avec des données manquantes, des doublons et des mauvais types
donnees_sales = {
    'Nom': ['Sophie', 'Paul', 'Sophie', 'Julie', 'Arthur', None],
    'Age': ['29', '42', '29', np.nan, '31', '50'], # Âges sous forme de strings et un NaN
    'Salaire': [2500.0, 3100.0, 2500.0, 4000.0, np.nan, 1800.0],
    'Ville': ['Paris', 'Lyon', 'Paris', 'Lille', 'Nantes', np.nan]
}
df = pd.DataFrame(donnees_sales)
print("\n👉 DataFrame brut avec anomalies :")
print(df)


# --- 5.1 Détection et gestion des valeurs manquantes ---
print_separator("5.1 Détection et Traitement des valeurs manquantes (NaN)")

# Détection
print("👉 Nombre de valeurs manquantes par colonne (df.isna().sum()) :")
print(df.isna().sum())
print()

# A) Option 1 : Suppression (dropna)
# Supprime toute ligne contenant au moins un NaN
df_sans_nan = df.dropna()
print("👉 Après suppression de toutes les lignes avec NaN (df.dropna()) :")
print(df_sans_nan)
print()

# B) Option 2 : Remplacement (fillna)
# Remplir par une valeur par défaut ou calculée (moyenne)
print("👉 Remplacement des NaN de 'Salaire' par la moyenne :")
moyenne_salaire = df['Salaire'].mean()
print(f"Moyenne calculée : {moyenne_salaire}")
df_rempli = df.copy()
df_rempli['Salaire'] = df_rempli['Salaire'].fillna(moyenne_salaire)
# Remplir la ville par 'Inconnue'
df_rempli['Ville'] = df_rempli['Ville'].fillna('Inconnue')
print(df_rempli)
print()


# --- 5.2 Détection et gestion des doublons ---
print_separator("5.2 Détection et Traitement des doublons")

# Label : duplicated et drop_duplicates
# Description :
# - df.duplicated() renvoie True si une ligne est identique à une ligne précédente.
# - df.drop_duplicates() supprime les lignes doublons en ne gardant que la première occurrence (par défaut).

print("👉 Lignes identifiées comme doublons (df.duplicated()) :")
print(df.duplicated())
print()

df_sans_doublons = df.drop_duplicates()
print("👉 Après suppression des doublons (df.drop_duplicates()) :")
print(df_sans_doublons)
print()


# --- 5.3 Conversion de types de données ---
print_separator("5.3 Conversion de Types (astype)")

# Label : astype
# Description : Force la conversion d'une colonne vers un autre type (int, float, str, category, datetime...).

print("👉 Types actuels des colonnes :")
print(df.dtypes)
print()

# Convertissons 'Age' de string vers numérique
# On nettoie d'abord en remplaçant le NaN d'âge par 0 ou en le supprimant pour pouvoir convertir proprement
df_clean = df.copy()
df_clean['Age'] = df_clean['Age'].fillna(0).astype(int)
print("👉 Après conversion de 'Age' en entier (int) :")
print(df_clean)
print(f"Nouveau type de 'Age' : {df_clean['Age'].dtype}")
print()
