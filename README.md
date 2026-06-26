# 🎓 Guide Complet Pandas : De Débutant à Pro 🐼

[![Pandas](https://img.shields.io/badge/Library-Pandas-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Python](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Educational-brightgreen?style=flat-square)](#)

Bienvenue dans ce guide d'apprentissage pratique de **Pandas**, la bibliothèque incontournable en Python pour la manipulation, le nettoyage, et l'analyse de données structurées.

Ce dépôt a été conçu pour qu'un **débutant complet** comprenne exactement chaque concept, pourquoi il est utilisé et comment l'implémenter.

<br>

---

<br>

#### 📌 Sommaire

1. [Pourquoi apprendre Pandas ?](#1-pourquoi-apprendre-pandas-)
2. [Installation Professionnelle](#2-installation-professionnelle-)
3. [Structure de la Formation Interactive](#3-structure-de-la-formation-interactive-)
4. [Chapitres de Cours](#4-chapitres-de-cours)
   - [Chapitre 1 : Création de Structures](#chapitre-1--création-de-structures)
   - [Chapitre 2 : Importation et Exportation](#chapitre-2--importation-et-exportation)
   - [Chapitre 3 : Exploration Initiale](#chapitre-3--exploration-initiale)
   - [Chapitre 4 : Sélection et Filtrage](#chapitre-4--sélection-et-filtrage)
   - [Chapitre 5 : Nettoyage de Données](#chapitre-5--nettoyage-de-données)
   - [Chapitre 6 : Opérations sur les Colonnes](#chapitre-6--opérations-sur-les-colonnes)
   - [Chapitre 7 : Regroupements et Agrégations](#chapitre-7--regroupements-et-agrégations)
   - [Chapitre 8 : Combinaison de Datasets](#chapitre-8--combinaison-de-datasets)
5. [Ressources Supplémentaires](#5-ressources-supplémentaires)

<br>

---

<br>

### 1. Pourquoi apprendre Pandas ? 💡

Pandas est la pierre angulaire de la science des données en Python. Construit sur NumPy, il offre des structures de données intuitives et performantes :
- **`Series` :** Tableaux à une dimension indexés (comme une colonne de tableur).
- **`DataFrame` :** Tableaux à deux dimensions indexés (comme une feuille de calcul Excel ou une table SQL).
- **Flexibilité :** Gestion automatique des alignements de données, manipulation simple des valeurs manquantes, et fusion de bases de données ultra-rapide.

<br>

---

<br>

### 2. Installation Professionnelle ⚙️

Pour travailler proprement, créez votre environnement virtuel Python avant d'installer Pandas et ses dépendances (comme openpyxl pour Excel).

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Installation de Pandas et de ses moteurs d'importation optionnels
pip install pandas openpyxl lxml
```

<br>

---

<br>

### 3. Structure de la Formation Interactive 📂

Vous pouvez exécuter chaque script indépendamment ou utiliser le menu interactif principal :

| Fichier | Titre | Description |
| :--- | :--- | :--- |
| 🚀 **[learn_pandas.py](file:///j:/www/python/Pandas/learn_pandas.py)** | **Menu Principal** | **Script interactif pour lancer tous les chapitres.** |
| 📁 **[01_creation_structures.py](file:///j:/www/python/Pandas/01_creation_structures.py)** | Chapitre 1 | Création de `Series` et `DataFrame` (listes, dicts). |
| 📁 **[02_import_export.py](file:///j:/www/python/Pandas/02_import_export.py)** | Chapitre 2 | Import/Export (CSV, Excel, JSON). |
| 📁 **[03_exploration_donnees.py](file:///j:/www/python/Pandas/03_exploration_donnees.py)** | Chapitre 3 | Méthodes d'exploration (`head`, `info`, `describe`). |
| 📁 **[04_selection_filtrage.py](file:///j:/www/python/Pandas/04_selection_filtrage.py)** | Chapitre 4 | Accès aux données avec `.loc`, `.iloc` et filtres logiques. |
| 📁 **[05_nettoyage_donnees.py](file:///j:/www/python/Pandas/05_nettoyage_donnees.py)** | Chapitre 5 | Gestion des valeurs `NaN`, doublons et types (`astype`). |
| 📁 **[06_manipulation_colonnes.py](file:///j:/www/python/Pandas/06_manipulation_colonnes.py)** | Chapitre 6 | Création, modification et application de fonctions (`apply`). |
| 📁 **[07_regroupement_aggregation.py](file:///j:/www/python/Pandas/07_regroupement_aggregation.py)** | Chapitre 7 | Agrégations et analyses par groupes avec `.groupby()`. |
| 📁 **[08_combinaison_datasets.py](file:///j:/www/python/Pandas/08_combinaison_datasets.py)** | Chapitre 8 | Jointures et concaténations (`merge`, `concat`). |

<br>

---

<br>

### 4. Chapitres de Cours

#### Chapitre 1 : Création de Structures

* **🏷️ Label : `pd.Series`**  
  *Crée un tableau unidimensionnel étiqueté.*
  ```python
  s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
  ```
* **🏷️ Label : `pd.DataFrame`**  
  *Crée une table bidimensionnelle à partir d'un dictionnaire.*
  ```python
  df = pd.DataFrame({'Nom': ['Alice', 'Bob'], 'Âge': [25, 30]})
  ```

<br>

---

<br>

#### Chapitre 2 : Importation et Exportation

* **🏷️ Label : `pd.read_csv` & `to_csv`**  
  *Lit et écrit des fichiers CSV.*
  ```python
  df = pd.read_csv('donnees.csv')
  df.to_csv('export.csv', index=False)
  ```
* **🏷️ Label : `pd.read_excel` & `to_excel`**  
  *Lit et écrit des feuilles Excel (nécessite `openpyxl`).*
  ```python
  df = pd.read_excel('rapport.xlsx', sheet_name='Feuille1')
  ```

<br>

---

<br>

#### Chapitre 3 : Exploration Initiale

* **🏷️ Label : `.head()`, `.tail()`, `.sample()`**  
  *Affiche les premières, dernières ou un échantillon de lignes.*
  ```python
  df.head(5)
  ```
* **🏷️ Label : `.info()`, `.describe()`**  
  *Affiche un aperçu structurel (types de colonnes, mémoire) ou des statistiques descriptives.*
  ```python
  df.info()
  df.describe()
  ```

<br>

---

<br>

#### Chapitre 4 : Sélection et Filtrage

* **🏷️ Label : `.loc` vs `.iloc`**  
  *`.loc` sélectionne par label/nom de ligne et colonne. `.iloc` sélectionne par position entière (indices numériques).*
  ```python
  df.loc[0, 'Nom'] # Ligne 0, colonne 'Nom'
  df.iloc[0, 1]    # Ligne 0, 2ème colonne
  ```
* **🏷️ Label : Filtrage Booléen**  
  *Sélectionne les lignes répondant à des conditions logiques.*
  ```python
  adultes = df[df['Âge'] >= 18]
  ```

<br>

---

<br>

#### Chapitre 5 : Nettoyage de Données

* **🏷️ Label : Gestion des NaN (`dropna()`, `fillna()`)**  
  *Supprime ou remplace les valeurs manquantes.*
  ```python
  df_propre = df.dropna()
  df['Âge'] = df['Âge'].fillna(df['Âge'].mean())
  ```
* **🏷️ Label : Suppression des Doublons (`drop_duplicates()`)**  
  *Supprime les lignes identiques du DataFrame.*
  ```python
  df = df.drop_duplicates()
  ```

<br>

---

<br>

#### Chapitre 6 : Opérations sur les Colonnes

* **🏷️ Label : `.apply()` et `.map()`**  
  *Applique une fonction personnalisée sur les éléments d'une colonne ou du DataFrame.*
  ```python
  df['Prix_TTC'] = df['Prix_HT'].apply(lambda x: x * 1.20)
  ```

<br>

---

<br>

#### Chapitre 7 : Regroupements et Agrégations

* **🏷️ Label : `.groupby()` et `.agg()`**  
  *Regroupe par une ou plusieurs colonnes et applique des fonctions de résumé.*
  ```python
  df.groupby('Ville')['Salaire'].mean()
  df.groupby('Service').agg({'Salaire': 'mean', 'Âge': 'max'})
  ```

<br>

---

<br>

#### Chapitre 8 : Combinaison de Datasets

* **🏷️ Label : `pd.concat()`**  
  *Empile des DataFrames horizontalement ou verticalement.*
  ```python
  df_total = pd.concat([df1, df2], axis=0)
  ```
* **🏷️ Label : `pd.merge()`**  
  *Réalise une jointure relationnelle SQL (inner, left, right, outer).*
  ```python
  df_fusion = pd.merge(df_clients, df_commandes, on='client_id', how='inner')
  ```

<br>

---

<br>

### 5. Ressources Supplémentaires 📚

- 🔗 [Documentation officielle Pandas](https://pandas.pydata.org/docs/)
- 🔗 [Pandas 10 minutes guide](https://pandas.pydata.org/docs/user_guide/10min.html)
