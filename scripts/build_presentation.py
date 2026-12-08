"""Extraire les interprétations taguées et générer la présentation HTML."""
from pathlib import Path
import re
import subprocess
import argparse
import nbformat

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'reports'
QMD = REPORTS / 'presentation.qmd'
DEST = REPORTS / '_presentation_cells'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--extract-only', action='store_true')
    args = parser.parse_args()
    text = QMD.read_text(encoding='utf-8')
    wanted = re.findall(r'\{\{< include _presentation_cells/_([\w-]+)\.md >\}\}', text)
    # Le chemin relatif réel est ../notebooks/.
    embeds = re.findall(r'\{\{< embed \.\./notebooks/([^#]+)#([\w-]+) >\}\}', text)
    cells = {}
    for path in sorted((ROOT / 'notebooks').glob('*.ipynb')):
        nb = nbformat.read(path, as_version=4)
        for cell in nb.cells:
            for tag in cell.metadata.get('tags', []):
                cells.setdefault(tag, []).append((path.name, cell))

    def find(tag, kind, filename=None):
        matches = cells.get(tag, [])
        if len(matches) != 1:
            raise ValueError(f'{tag}: {len(matches)} cellules trouvées (une attendue)')
        name, cell = matches[0]
        if cell.cell_type != kind or (filename and filename != name):
            raise ValueError(f'{tag}: type ou notebook inattendu')
        return cell

    # Tout valider avant de créer les fichiers.
    extracted = {}
    for tag in wanted:
        cell = find(tag, 'markdown')
        # Garder le texte, mais transformer les titres internes en gras
        # pour préserver la hiérarchie du sommaire du rapport.
        source = re.sub(r'^#{1,6}\s+(.+?)\s*$', r'**\1**', cell.source, flags=re.M)
        extracted[tag] = source.strip() + '\n'
    for filename, tag in embeds:
        cell = find(tag, 'code', filename)
        if not cell.get('outputs') or any(o.output_type == 'error' for o in cell.outputs):
            raise ValueError(f'{tag}: sortie absente ou erreur enregistrée')

    DEST.mkdir(exist_ok=True)
    for tag, source in extracted.items():
        (DEST / f'_{tag}.md').write_text(source, encoding='utf-8')
    print(f'{len(extracted)} interprétations et {len(embeds)} sorties validées.')
    if not args.extract_only:
        subprocess.run(['quarto', 'render', str(QMD), '--to', 'html'], cwd=ROOT, check=True)
        print(f'HTML : {REPORTS / "presentation.html"}')


if __name__ == '__main__':
    main()
