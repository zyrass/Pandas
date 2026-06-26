import pandas as pd
import os

def print_separator(title):
    print("\n" + "=" * 80)
    print(f" {title.upper()} ")
    print("=" * 80)

# =====================================================================
# CHAPITRE 2 : IMPORTATION ET EXPORTATION DE DONNÉES
# =====================================================================
print_separator("Chapitre 2 : Importation et Exportation")
print("Pandas permet d'échanger des données avec une multitude de formats de fichiers.")

# Créons un DataFrame de démonstration pour notre chapitre
data = {
    'Nom': ['Marc', 'Sophie', 'Jean', 'Lucie'],
    'Age': [28, 34, 45, 22],
    'Ville': ['Nantes', 'Lyon', 'Paris', 'Lille'],
    'Score': [85.5, 92.0, 78.4, 95.0]
}
df_demo = pd.DataFrame(data)
print("\n👉 DataFrame de démonstration à exporter :")
print(df_demo)

# Crée un sous-dossier de sortie temporaire dans le projet
output_dir = "donnees_temp"
os.makedirs(output_dir, exist_ok=True)


# --- 2.1 Format CSV ---
print_separator("2.1 Format CSV (Comma-Separated Values)")

# Signature exportation : df.to_csv(path_or_buf, sep=',', index=True, encoding='utf-8')
# Signature importation : pd.read_csv(filepath_or_buffer, sep=',', header='infer', encoding=None)
# Label : Exportation et Importation CSV

csv_path = os.path.join(output_dir, "scores.csv")

# Exportation sans écrire l'index numérique de ligne
df_demo.to_csv(csv_path, index=False, sep=';', encoding='utf-8')
print(f"✅ DataFrame exporté avec succès dans : {csv_path}")

# Importation
df_csv = pd.read_csv(csv_path, sep=';', encoding='utf-8')
print("👉 DataFrame réimporté depuis le fichier CSV :")
print(df_csv)
print()


# --- 2.2 Format Excel ---
print_separator("2.2 Format Excel (.xlsx)")

# Signature exportation : df.to_excel(excel_writer, sheet_name='Sheet1', index=True)
# Signature importation : pd.read_excel(io, sheet_name=0)
# Label : Exportation et Importation Excel

excel_path = os.path.join(output_dir, "scores.xlsx")

try:
    # Exportation (openpyxl doit être installé)
    df_demo.to_excel(excel_path, sheet_name="Membres", index=False)
    print(f"✅ DataFrame exporté avec succès dans : {excel_path}")

    # Importation
    df_excel = pd.read_excel(excel_path, sheet_name="Membres")
    print("👉 DataFrame réimporté depuis Excel :")
    print(df_excel)
except ImportError:
    print("⚠️ Le module 'openpyxl' n'est pas installé. L'exportation/importation Excel est sautée.")
    print("   Pour l'installer : pip install openpyxl")
print()


# --- 2.3 Format JSON ---
print_separator("2.3 Format JSON (JavaScript Object Notation)")

# Signature exportation : df.to_json(path_or_buf, orient=None)
# Signature importation : pd.read_json(path_or_buf, orient=None)
# Label : Exportation et Importation JSON

json_path = os.path.join(output_dir, "scores.json")

# Exportation avec l'orientation 'records' (liste de dictionnaires)
df_demo.to_json(json_path, orient='records', indent=4)
print(f"✅ DataFrame exporté avec succès dans : {json_path}")

# Importation
df_json = pd.read_json(json_path, orient='records')
print("👉 DataFrame réimporté depuis JSON :")
print(df_json)
print()

# Nettoyage des fichiers temporaires à la fin du chapitre
print("🧹 Nettoyage : Les fichiers temporaires ont été générés dans le dossier 'donnees_temp'.")
