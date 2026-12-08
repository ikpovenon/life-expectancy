
# Importer les bibliothèques nécessaires
from pathlib import Path
import nbformat
import pandas as pd

# Définir les chemins du projet
ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"
REPORTS = ROOT / "reports"

# Créer une liste pour stocker les informations
inventory = []

# Parcourir tous les notebooks
for path in sorted(NOTEBOOKS.glob("*.ipynb")):

    # Lire le notebook sans exécuter ses cellules
    notebook = nbformat.read(path, as_version=4)

    # Parcourir les cellules du notebook
    for index, cell in enumerate(notebook.cells):

        # Récupérer les sorties enregistrées
        outputs = cell.get("outputs", [])

        # Identifier les formats des résultats
        mime_types = set()

        for output in outputs:

            mime_types.update(output.get("data", {}).keys())

            if output.output_type == "stream":
                mime_types.add("text/plain")

            elif output.output_type == "error":
                mime_types.add("error")

        # Ajouter les informations à l'inventaire
        inventory.append({
            "notebook": path.name,
            "cell_index": index,
            "cell_id": cell.get("id", ""),
            "cell_type": cell.cell_type,
            "tags": ", ".join(cell.metadata.get("tags", [])),
            "source": cell.source,
            "execution_count": cell.get("execution_count"),
            "output_count": len(outputs),
            "output_types": ", ".join(sorted(mime_types)),
            "has_graphic": any(
                mime.startswith("image/")
                or mime == "application/vnd.plotly.v1+json"
                for mime in mime_types
            ),
            "has_html": "text/html" in mime_types
        })

# Transformer l'inventaire en DataFrame
df_inventory = pd.DataFrame(inventory)

# Exporter l'inventaire au format CSV
REPORTS.mkdir(parents=True, exist_ok=True)

output_path = REPORTS / "notebook_inventory.csv"

df_inventory.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

# Afficher une synthèse par notebook
summary = df_inventory.groupby("notebook").agg(
    cells=("cell_index", "count"),
    markdown=("cell_type", lambda x: (x == "markdown").sum()),
    code=("cell_type", lambda x: (x == "code").sum()),
    graphics=("has_graphic", "sum"),
    html_outputs=("has_html", "sum")
)

print("\nINVENTAIRE DES NOTEBOOKS\n")
print(summary.to_string())

# Afficher les statistiques globales
print("\nNombre de notebooks :", df_inventory["notebook"].nunique())
print("Nombre total de cellules :", len(df_inventory))
print("Cellules avec graphiques :", df_inventory["has_graphic"].sum())

print(f"\nInventaire enregistré dans : {output_path}")
