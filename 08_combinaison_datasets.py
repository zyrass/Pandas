import pandas as pd

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 8 : COMBINAISON DE JEUX DE DONNÉES (CONCAT ET MERGE)
# =====================================================================
print_separator("Chapitre 8 : Combinaison de Jeux de Données")
print("Rassembler des sources de données distinctes est indispensable en science des données.")

# Jeux de données d'exemple pour la concaténation
df_nord = pd.DataFrame({
    'Employe': ['Alice', 'Bob'],
    'Service': ['Ventes', 'RH'],
    'Salaire': [2800, 2500]
}, index=[1, 2])

df_sud = pd.DataFrame({
    'Employe': ['Charlie', 'David'],
    'Service': ['Ventes', 'IT'],
    'Salaire': [3200, 3000]
}, index=[3, 4])


# --- 8.1 Concaténation (.concat) ---
print_separator("8.1 Concaténation de DataFrames (pd.concat)")

# Label : pd.concat
# Description : Empile des DataFrames le long d'un axe (verticalement par défaut, ou horizontalement).

# Concaténation verticale (empiler les lignes)
df_total_vertical = pd.concat([df_nord, df_sud], axis=0)
print("👉 Concaténation verticale (axis=0) :")
print(df_total_vertical)
print()

# Concaténation horizontale (alignement par index)
# Créons un DataFrame avec des informations complémentaires pour les mêmes index 1 et 2
df_info = pd.DataFrame({
    'Ville': ['Lille', 'Amiens'],
    'Anciennete': [3, 5]
}, index=[1, 2])

df_total_horizontal = pd.concat([df_nord, df_info], axis=1)
print("👉 Concaténation horizontale (axis=1, alignement par index) :")
print(df_total_horizontal)
print()


# --- 8.2 Jointures relationnelles (.merge) ---
print_separator("8.2 Jointures comme en SQL (pd.merge)")

# Label : pd.merge
# Description : Réalise des jointures basées sur une ou plusieurs colonnes clés communes (similaire aux JOIN SQL).

# Tables d'exemple
df_employes = pd.DataFrame({
    'Emp_ID': [1, 2, 3, 4],
    'Nom': ['Sophie', 'Paul', 'Julie', 'Arthur'],
    'Dep_ID': [10, 20, 10, 99] # 99 n'existe pas dans les départements
})

df_departements = pd.DataFrame({
    'Dep_ID': [10, 20, 30],
    'Nom_Dep': ['Marketing', 'Ingénierie', 'Finance']
})

print("👉 Table Employés :")
print(df_employes)
print("\n👉 Table Départements :")
print(df_departements)
print()

# A) Inner Join (Intersection - uniquement les clés présentes dans les deux tables)
df_inner = pd.merge(df_employes, df_departements, on='Dep_ID', how='inner')
print("👉 Jointure interne (how='inner') - Uniquement les départements valides :")
print(df_inner)
print()

# B) Left Join (Tous les employés, départements correspondants ou NaN)
df_left = pd.merge(df_employes, df_departements, on='Dep_ID', how='left')
print("👉 Jointure gauche (how='left') - Garde tous les employés (ex: Arthur avec NaN) :")
print(df_left)
print()

# C) Outer Join (Union - toutes les lignes des deux côtés)
df_outer = pd.merge(df_employes, df_departements, on='Dep_ID', how='outer')
print("👉 Jointure externe (how='outer') - Inclut le département 30 (Finance) vide d'employés :")
print(df_outer)
print()
