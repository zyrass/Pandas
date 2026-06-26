import pandas as pd
import numpy as np

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 7 : REGROUPEMENT ET AGRÉGATION DE DONNÉES (GROUPBY ET AGG)
# =====================================================================
print_separator("Chapitre 7 : Regroupement et Agrégation")
print("Le regroupement (groupby) permet de segmenter vos données pour calculer des statistiques par groupe.")

# Générons un jeu de données de ventes
donnees_ventes = {
    'Magasin': ['Paris', 'Lyon', 'Paris', 'Marseille', 'Lyon', 'Marseille', 'Paris', 'Lyon'],
    'Rayon': ['Électronique', 'Électronique', 'Mode', 'Mode', 'Mode', 'Électronique', 'Mode', 'Mode'],
    'Ventes_EUR': [1500, 1200, 800, 950, 1100, 1300, 750, 600],
    'Clients': [45, 30, 25, 40, 35, 38, 22, 18]
}
df_ventes = pd.DataFrame(donnees_ventes)
print("\n👉 DataFrame des ventes initiales :")
print(df_ventes)


# --- 7.1 Regroupement simple (.groupby) ---
print_separator("7.1 Regroupement simple et calcul d'agrégat")

# Label : groupby et moyenne
# Description : Regroupe par magasin et calcule la somme ou moyenne des ventes par magasin.

ventes_par_magasin = df_ventes.groupby('Magasin')['Ventes_EUR'].sum()
print("👉 Ventes totales par Magasin (groupby('Magasin')['Ventes_EUR'].sum()) :")
print(ventes_par_magasin)
print()


# --- 7.2 Regroupement multi-colonnes ---
print_separator("7.2 Regroupement multi-colonnes")

# On peut grouper par plusieurs critères
ventes_magasin_rayon = df_ventes.groupby(['Magasin', 'Rayon'])['Ventes_EUR'].mean()
print("👉 Ventes moyennes par Magasin ET par Rayon :")
print(ventes_magasin_rayon)
print()


# --- 7.3 Agrégations multiples avec .agg() ---
print_separator("7.3 Agrégations multiples avec .agg()")

# Label : agg
# Description : Permet de calculer plusieurs statistiques différentes d'un coup, voire différentes statistiques pour différentes colonnes.

# Calculer somme et moyenne des ventes, et le maximum de clients par Magasin
agregation_magasin = df_ventes.groupby('Magasin').agg({
    'Ventes_EUR': ['sum', 'mean'],
    'Clients': 'max'
})
print("👉 Tableau d'agrégations personnalisées (.agg()) :")
print(agregation_magasin)
print()


# --- 7.4 Remise à plat de l'index (reset_index) ---
print_separator("7.4 Remise à plat des index (reset_index)")

# Label : reset_index
# Description : Après un groupby, les colonnes de regroupement deviennent des index. reset_index() permet de les repasser en colonnes normales de DataFrame pour faciliter les manipulations suivantes.

df_plat = ventes_magasin_rayon.reset_index()
print("👉 Après .reset_index() sur le résultat multi-index :")
print(df_plat)
print()
