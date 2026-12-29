#!/usr/bin/env python3
"""Génère js/questions.js, les images et les cours à partir du dossier Donnees de Baselabowin.

Usage :
    python outils/build_questions.py [dossier_Donnees]

À relancer après toute modification des questions ou des cours (après Creation/construire.py),
puis augmenter les numéros ?v= des fichiers dans index.html.
Python 3 avec Pillow.
"""
import json
import shutil
import sys
from pathlib import Path

from PIL import Image

RACINE = Path(__file__).resolve().parent.parent
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE.parent / "BaseGOLABO" / "Baselabowin" / "Donnees"


def tableau(nom):
    lignes = [l.split("\t") for l in (SOURCE / nom).read_text(encoding="utf-8-sig").splitlines() if l.strip()]
    return [dict(zip(lignes[0], l + [""] * (len(lignes[0]) - len(l)))) for l in lignes[1:]]


def main():
    themes = sorted(tableau("themes.txt"), key=lambda t: int(t["Theme"]))
    (RACINE / "images").mkdir(exist_ok=True)
    (RACINE / "cours").mkdir(exist_ok=True)

    cours = []
    for t in themes:
        source = SOURCE / "Cours" / t["Cours"]
        if source.is_file():
            shutil.copy2(source, RACINE / "cours" / source.name)
            cours.append(source.name)
        else:
            cours.append("")
            print("Cours absent :", t["Cours"])

    questions, ignorees = [], []
    for q in tableau("questions.txt"):
        theme, ordre = int(q["Theme"]), int(q["Ordre"])
        reponses = [r for r in (q["RepA"].strip(), q["RepB"].strip(), q["RepC"].strip()) if r]
        bonne = "ABC".find(q["BonneRep"].strip().upper() or "?")
        if bonne < 0 or bonne >= len(reponses):
            ignorees.append(f"{theme}-{ordre}")
            continue
        image = ""
        source = SOURCE / "Images" / q["Image"].strip()
        if q["Image"].strip() and source.is_file():
            image = source.stem + ".webp"  # WebP : environ dix fois plus léger que le PNG d'origine
            cible = RACINE / "images" / image
            if not cible.exists() or cible.stat().st_mtime < source.stat().st_mtime:
                with Image.open(source) as im:
                    im.thumbnail((1200, 1200))
                    im.save(cible, "WEBP", quality=85, method=6)
        questions.append({
            "id": theme * 100 + ordre,  # le suivi des élèves est lié à ce numéro
            "theme": theme - 1,
            "chapitre": q["Chapitre"].strip(),
            "consigne": q["Consigne"].strip(),
            "question": q["Libelle"].strip(),
            "reponses": reponses,
            "bonne": bonne,
            "image": image,
        })

    assert len({q["id"] for q in questions}) == len(questions), "numéros de question en double"
    contenu = (
        "// Fichier généré par outils/build_questions.py : ne pas modifier à la main.\n"
        "window.THEMES = " + json.dumps([t["Titre"] for t in themes], ensure_ascii=False) + ";\n"
        "window.COURS = " + json.dumps(cours, ensure_ascii=False) + ";\n"
        "window.QUESTIONS = " + json.dumps(questions, ensure_ascii=False, indent=1) + ";\n"
    )
    (RACINE / "js").mkdir(exist_ok=True)
    (RACINE / "js" / "questions.js").write_text(contenu, encoding="utf-8")
    print(f"{len(questions)} questions, {sum(1 for c in cours if c)} cours.")
    if ignorees:
        print("Ignorées (bonne réponse absente) :", ignorees)


if __name__ == "__main__":
    main()
