# Attribution des tags de présentation (sans exécution des notebooks).
from pathlib import Path
import argparse
import csv
import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"
REPORTS = ROOT / "reports"

# Sélection validée à partir de notebook_inventory.csv.
# Chaque entrée : index initial, identifiant stable, type, tag.
SELECTION = {'01_diagnostic_initial_qualite_des_donnees.ipynb': [(1, '1fc76e9b', 'markdown', 'diagnostic-md-001'),
                                                     (10, 'e9796fcd', 'code', 'diagnostic-res-010'),
                                                     (25, 'cb85fc28', 'code', 'diagnostic-fig-025'),
                                                     (26, '9bab154e', 'markdown', 'diagnostic-md-026'),
                                                     (28, '3bce5a06', 'code', 'diagnostic-tab-028'),
                                                     (30, '56ee70d5', 'markdown', 'diagnostic-md-030'),
                                                     (40, '315a710e', 'code', 'diagnostic-fig-040'),
                                                     (41, '04444260', 'markdown', 'diagnostic-md-041'),
                                                     (45, '9aa389c3', 'markdown', 'diagnostic-md-045'),
                                                     (55, 'f855773c', 'markdown', 'diagnostic-md-055'),
                                                     (78, '9d412953', 'code', 'diagnostic-tab-078'),
                                                     (79, 'afcb0635', 'markdown', 'diagnostic-md-079'),
                                                     (99, 'eb1a4474', 'code', 'diagnostic-fig-099'),
                                                     (102, 'a6ae5461', 'code', 'diagnostic-tab-102'),
                                                     (104, 'f201061f', 'markdown', 'diagnostic-md-104')],
 '02_preparation_fiabilisation_des_donnees.ipynb': [(61, 'c707c10a', 'code', 'fiabilisation-tab-061'),
                                                    (173, 'bf238016', 'code', 'fiabilisation-fig-173'),
                                                    (174, 'ba3c01cb', 'markdown', 'fiabilisation-md-174'),
                                                    (184, '72fa78ee', 'markdown', 'fiabilisation-md-184'),
                                                    (185, 'd6709138', 'markdown', 'fiabilisation-md-185'),
                                                    (189, '39708ef5', 'markdown', 'fiabilisation-md-189'),
                                                    (190, '8f14219d', 'code', 'fiabilisation-tab-190'),
                                                    (191, 'b16574e3', 'markdown', 'fiabilisation-md-191')],
 '03_LEP_14_classement_pays.ipynb': [(0, '5348769f', 'markdown', 'lep-14-md-000'),
                                     (17, '30195142', 'markdown', 'lep-14-md-017'),
                                     (21, '74fa93ba', 'code', 'lep-14-fig-021'),
                                     (22, 'd11f277b', 'markdown', 'lep-14-md-022'),
                                     (25, '450dc128', 'code', 'lep-14-fig-025'),
                                     (26, '01916382', 'markdown', 'lep-14-md-026'),
                                     (28, '1a428ad3', 'code', 'lep-14-tab-028'),
                                     (29, '4e632368', 'markdown', 'lep-14-md-029'),
                                     (31, 'b969cb44', 'code', 'lep-14-fig-031'),
                                     (32, '16d06c75', 'markdown', 'lep-14-md-032'),
                                     (44, '284d4cb3', 'code', 'lep-14-res-044'),
                                     (45, '9bb7030b', 'markdown', 'lep-14-md-045'),
                                     (47, '2a345993', 'code', 'lep-14-fig-047'),
                                     (48, '743744e2', 'markdown', 'lep-14-md-048'),
                                     (50, '342130de', 'code', 'lep-14-fig-050'),
                                     (52, 'a15d6b2a', 'code', 'lep-14-fig-052'),
                                     (53, '26665aff', 'markdown', 'lep-14-md-053'),
                                     (54, 'b19c437b', 'markdown', 'lep-14-md-054')],
 '04_LEP_15_statut_developpement.ipynb': [(0, 'cd19fb71', 'markdown', 'lep-15-md-000'),
                                          (11, '47419842', 'code', 'lep-15-tab-011'),
                                          (12, '531d7bad', 'markdown', 'lep-15-md-012'),
                                          (13, '93c45c2e', 'code', 'lep-15-fig-013'),
                                          (14, '9fd45c4b', 'markdown', 'lep-15-md-014'),
                                          (21, '51636708', 'code', 'lep-15-fig-021'),
                                          (22, '41faf56f', 'markdown', 'lep-15-md-022'),
                                          (23, '0f9a455f', 'markdown', 'lep-15-md-023'),
                                          (25, 'f455244a', 'markdown', 'lep-15-md-025'),
                                          (27, '1caf3269', 'code', 'lep-15-tab-027'),
                                          (31, 'e9c87119', 'markdown', 'lep-15-md-031'),
                                          (32, '426e29a0', 'markdown', 'lep-15-md-032')],
 '05_LEP_16_evolution_temporelle.ipynb': [(0, '5ead6efa', 'markdown', 'lep-16-md-000'),
                                          (4, 'f1e9fe6f', 'markdown', 'lep-16-md-004'),
                                          (6, '9be05d2e', 'markdown', 'lep-16-md-006'),
                                          (12, '5265d3c8', 'code', 'lep-16-fig-012'),
                                          (13, 'bb87df7b', 'markdown', 'lep-16-md-013'),
                                          (22, '0e93e9a9', 'code', 'lep-16-fig-022'),
                                          (23, 'f067e1ef', 'markdown', 'lep-16-md-023'),
                                          (25, '19395f92', 'code', 'lep-16-fig-025'),
                                          (26, '89183608', 'markdown', 'lep-16-md-026'),
                                          (29, '0e1e22b8', 'markdown', 'lep-16-md-029'),
                                          (30, '2b8fe939', 'markdown', 'lep-16-md-030')],
 '06_LEP_17_facteurs_sanitaires.ipynb': [(0, 'de12dc77', 'markdown', 'lep-17-md-000'),
                                         (28, 'b40444a5', 'markdown', 'lep-17-md-028'),
                                         (45, '5061e206', 'code', 'lep-17-tab-045'),
                                         (47, 'c46d11fc', 'markdown', 'lep-17-md-047'),
                                         (50, 'aef37603', 'markdown', 'lep-17-md-050'),
                                         (53, '17aad5e4', 'code', 'lep-17-fig-053'),
                                         (54, 'c5a5df1f', 'markdown', 'lep-17-md-054'),
                                         (59, 'e7c1964f', 'code', 'lep-17-tab-059'),
                                         (60, '8da4bf6a', 'markdown', 'lep-17-md-060'),
                                         (61, '8d696eb0', 'code', 'lep-17-fig-061'),
                                         (62, '8f089811', 'markdown', 'lep-17-md-062')],
 '07_LEP_18_facteurs_socioeconomiques_educatifs.ipynb': [(0, '95064255', 'markdown', 'lep-18-md-000'),
                                                         (4, 'efdb71a5', 'markdown', 'lep-18-md-004'),
                                                         (8, 'c5e22857', 'markdown', 'lep-18-md-008'),
                                                         (15, 'eff5cd01', 'markdown', 'lep-18-md-015'),
                                                         (19, '8bba6f74', 'code', 'lep-18-fig-019'),
                                                         (20, '24dacebe', 'markdown', 'lep-18-md-020'),
                                                         (25, 'a59a1a15', 'code', 'lep-18-tab-025'),
                                                         (27, '03813a79', 'code', 'lep-18-fig-027'),
                                                         (28, 'e32e769b', 'markdown', 'lep-18-md-028'),
                                                         (31, '4ec26025', 'markdown', 'lep-18-md-031')],
 '08_LEP_19_associations_les_plus_fortes.ipynb': [(0, 'b7412f16', 'markdown', 'lep-19-objectif'),
                                                  (6, '941bb9b4', 'markdown', 'lep-19-methode'),
                                                  (7, '1c852921', 'code', 'lep-19-tab-01'),
                                                  (8, 'cfdf7fc8', 'markdown', 'lep-19-analyse-01'),
                                                  (10, '6279945d', 'code', 'lep-19-fig-01'),
                                                  (11, '4f879a98', 'markdown', 'lep-19-analyse-02'),
                                                  (12, '2004bd08', 'markdown', 'lep-19-conclusion')],
 '09_LEP_20_preparation_clustering_acp_modelisation.ipynb': [(0, 'a902804c', 'markdown', 'lep-20-md-000'),
                                                             (1, '141b5b7a', 'markdown', 'lep-20-md-001'),
                                                             (5, '27ea7093', 'markdown', 'lep-20-md-005'),
                                                             (6, '3da42c90', 'code', 'lep-20-tab-006'),
                                                             (7, '765e6633', 'markdown', 'lep-20-md-007'),
                                                             (8, 'c39cae4a', 'code', 'lep-20-res-008'),
                                                             (10, '2c6b01bf', 'markdown', 'lep-20-md-010'),
                                                             (12, 'b6072026', 'markdown', 'lep-20-md-012')],
 '10_LEP_100_acp_clustering_profils_pays.ipynb': [(0, 'ef4e7e1f', 'markdown', 'lep-100-md-000'),
                                                  (4, 'a80249bd', 'markdown', 'lep-100-md-004'),
                                                  (6, '643d54e3', 'markdown', 'lep-100-md-006'),
                                                  (10, '1e0e59e0', 'markdown', 'lep-100-md-010'),
                                                  (13, 'd43a7d2d', 'code', 'lep-100-fig-013'),
                                                  (14, 'b39a843e', 'markdown', 'lep-100-md-014'),
                                                  (20, '11ee5d7d', 'code', 'lep-100-fig-020'),
                                                  (21, '3fe07510', 'markdown', 'lep-100-md-021'),
                                                  (23, '5e30ab51', 'code', 'lep-100-fig-023'),
                                                  (24, '027bdf32', 'markdown', 'lep-100-md-024'),
                                                  (25, '5dd9cbd1', 'markdown', 'lep-100-md-025'),
                                                  (26, '729e5d4f', 'code', 'lep-100-tab-026'),
                                                  (27, '55d32807', 'markdown', 'lep-100-md-027'),
                                                  (30, '01497139', 'markdown', 'lep-100-md-030'),
                                                  (31, '3bc3aba0', 'code', 'lep-100-tab-031'),
                                                  (32, '86e2413d', 'markdown', 'lep-100-md-032'),
                                                  (35, '4144ba65', 'code', 'lep-100-fig-035'),
                                                  (36, '8c209268', 'markdown', 'lep-100-md-036'),
                                                  (39, '9cde3718', 'markdown', 'lep-100-md-039'),
                                                  (41, '06223351', 'code', 'lep-100-fig-041'),
                                                  (42, '0afdc580', 'markdown', 'lep-100-md-042'),
                                                  (43, '97cd87dd', 'markdown', 'lep-100-md-043')],
 '11_LEP_21_modele_reference.ipynb': [(0, '96f90515', 'markdown', 'lep-21-md-000'),
                                      (3, '9f8358a3', 'code', 'lep-21-res-003'),
                                      (5, 'a5138625', 'code', 'lep-21-tab-005'),
                                      (6, '9477f216', 'markdown', 'lep-21-md-006')],
 '12_LEP_22_comparaison_modeles.ipynb': [(0, 'a4a3ca14', 'markdown', 'lep-22-md-000'),
                                         (5, '071fccc4', 'code', 'lep-22-tab-005'),
                                         (6, 'bdd07512', 'markdown', 'lep-22-md-006'),
                                         (7, 'e1258c08', 'markdown', 'lep-22-md-007'),
                                         (8, '3765d4b9', 'code', 'lep-22-res-008'),
                                         (9, '313991ae', 'markdown', 'lep-22-md-009')],
 '13_LEP_23_interpretation_modele.ipynb': [(0, 'b30b3de0', 'markdown', 'lep-23-md-000'),
                                           (5, '67f60e42', 'code', 'lep-23-tab-005'),
                                           (8, 'c157281d', 'markdown', 'lep-23-md-008'),
                                           (9, 'bc08f0d8', 'code', 'lep-23-tab-009'),
                                           (10, '7f577dc2', 'markdown', 'lep-23-md-010'),
                                           (12, 'e4e0dcce', 'code', 'lep-23-tab-012'),
                                           (13, '142371d7', 'markdown', 'lep-23-md-013'),
                                           (14, '2348b4de', 'markdown', 'lep-23-md-014')],
 'demo_2016.ipynb': [(0, 'ca94c19d', 'markdown', 'demo-2016-md-000'),
                     (8, '0a04e663', 'markdown', 'demo-2016-md-008'),
                     (12, 'b92bbcea', 'markdown', 'demo-2016-md-012'),
                     (13, '2ca5fddb', 'code', 'demo-2016-tab-013'),
                     (14, 'aa1e626e', 'markdown', 'demo-2016-md-014')]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true",
                        help="Enregistrer les tags après validation complète")
    args = parser.parse_args()
    prepared = []
    rows = []
    # Vérifier toutes les références avant toute écriture.
    for filename, entries in SELECTION.items():
        path = NOTEBOOKS / filename
        notebook = nbformat.read(path, as_version=4)
        by_id = {cell.get("id"): (i, cell) for i, cell in enumerate(notebook.cells)}
        changed = False
        for old_index, cell_id, kind, tag in entries:
            if cell_id not in by_id:
                raise ValueError(f"Cellule introuvable : {filename} / {cell_id}")
            index, cell = by_id[cell_id]
            if cell.cell_type != kind:
                raise ValueError(f"Type inattendu : {filename} / {cell_id}")
            if kind == "code" and not any(o.get("output_type") != "error" for o in cell.get("outputs", [])):
                raise ValueError(f"Aucun résultat exploitable : {filename} / {cell_id}")
            if any(tag in other.get("metadata", {}).get("tags", [])
                   for i, other in enumerate(notebook.cells) if i != index):
                raise ValueError(f"Tag déjà utilisé ailleurs : {filename} / {tag}")
            tags = cell.metadata.setdefault("tags", [])
            if tag not in tags:
                tags.append(tag)
                changed = True
            rows.append((filename, index, cell_id, kind, tag))
        prepared.append((path, notebook, changed))
        print(f"{filename} : {len(entries)} cellules sélectionnées")
    print(f"\nTotal : {len(prepared)} notebooks, {len(rows)} cellules.")
    if not args.apply:
        print("Simulation uniquement : aucun fichier modifié.")
        return
    for path, notebook, changed in prepared:
        if changed:
            nbformat.write(notebook, path)
    REPORTS.mkdir(exist_ok=True)
    with (REPORTS / "presentation_tags.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["notebook", "cell_index", "cell_id", "cell_type", "tag"])
        writer.writerows(rows)
    print("Tags enregistrés. Référentiel : reports/presentation_tags.csv")


if __name__ == "__main__":
    main()
