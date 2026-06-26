import pandas as pd

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 6 : OPÉRATIONS ET MANIPULATION DE COLONNES
# =====================================================================
print_separator("Chapitre 6 : Manipulation de Colonnes")
print("Savoir ajouter, modifier et supprimer des variables est la base de l'ingénierie des données.")

# DataFrame d'exemple
donnees = {
    'Produit': ['Ordinateur', 'Écran', 'Clavier', 'Souris'],
    'Prix_HT_EUR': [800.0, 150.0, 45.0, 20.0],
    'Quantite': [5, 10, 25, 40],
    'Pays_Code': ['FR', 'DE', 'FR', 'IT']
}
df = pd.DataFrame(donnees)
print("\n👉 DataFrame initial :")
print(df)


# --- 6.1 Opérations arithmétiques et nouvelles colonnes ---
print_separator("6.1 Calculs simples et création de colonnes")

# Création par opération vectorisée simple
df['Total_HT_EUR'] = df['Prix_HT_EUR'] * df['Quantite']
print("👉 Ajout d'une colonne calculée 'Total_HT_EUR' (Prix * Quantité) :")
print(df)
print()


# --- 6.2 Utilisation de .apply() avec des fonctions personnalisées ---
print_separator("6.2 Application de fonctions avec .apply()")

# Label : apply
# Description : Applique une fonction sur chaque élément d'une colonne (ou sur chaque ligne). Idéal pour les logiques complexes.

# Exemple 1 : Fonction classique
def calculer_tva(prix):
    return prix * 1.20 # TVA 20%

df['Prix_TTC_EUR'] = df['Prix_HT_EUR'].apply(calculer_tva)
print("👉 Ajout du prix TTC via .apply(calculer_tva) :")
print(df)
print()

# Exemple 2 : Fonction lambda rapide
# Ajout d'un statut "Volume" basé sur la quantité : "Élevé" si Qte >= 20, sinon "Faible"
df['Statut_Volume'] = df['Quantite'].apply(lambda q: "Élevé" if q >= 20 else "Faible")
print("👉 Ajout de 'Statut_Volume' via une fonction lambda :")
print(df)
print()


# --- 6.3 Utilisation de .map() pour la correspondance ---
print_separator("6.3 Correspondance de valeurs avec .map()")

# Label : map
# Description : Remplace chaque valeur d'une Series par une autre valeur définie dans un dictionnaire de correspondance.

correspondance_pays = {
    'FR': 'France',
    'DE': 'Allemagne',
    'IT': 'Italie'
}
df['Pays_Nom'] = df['Pays_Code'].map(correspondance_pays)
print("👉 Traduction de 'Pays_Code' en 'Pays_Nom' via un dictionnaire dans .map() :")
print(df)
print()


# --- 6.4 Suppression de colonnes (.drop) ---
print_separator("6.4 Suppression de colonnes (.drop)")

# Label : drop
# Signature : df.drop(labels=None, axis=0, index=None, columns=None, inplace=False)

# Supprimons 'Pays_Code' car nous avons maintenant 'Pays_Nom'
df_nettoye = df.drop(columns=['Pays_Code'])
print("👉 DataFrame après suppression de 'Pays_Code' (df.drop(columns=['Pays_Code'])) :")
print(df_nettoye)
print()
