# Laboratoire WEB : essais et contrôles

Version web de `BaseGOLABO\Baselabowin`, sur le même moteur que BaseGOS71 WEB (`WEBGOTOPO`).
HTML / CSS / JavaScript, sans installation : ordinateur, tablette, téléphone (à l'horizontale).

**Lancer en local :** double-clic sur `Lancer Laboratoire WEB.bat` (http://localhost:8791, Python requis).

## Fenêtres

Démarrage → code d'accès (s'il y en a un) → identification → charte → référentiel → **menu** → **question** → **fin**.

- **Menu** : un bouton par thème (7 thèmes, 45 questions chacun), nombre de fois fait, bonnes réponses et erreurs du dernier essai.
- **Question** : un seul clic A / B / C, réponses mélangées, SUIVANT. La mascotte **COURS** ouvre le PDF du thème.
- **Fin** : note /20, chapitres à revoir, revoir les erreurs, recommencer.
- **Mon suivi** et **Espace formateur** (suivi des élèves, codes d'accès, import / export CSV).

## Différences avec BaseGOS71 WEB

- Accès libre : aucun code d'accès publié. Créez-en dans l'espace formateur.
- Envoi vers Google Sheets désactivé (`js/sync.js` vide). Utiliser une feuille distincte : `GUIDE_GOOGLE_SHEETS.md`.
- Code formateur : le même que celui de BaseGOS71 WEB. Pour le changer : `Changer le code formateur.bat`.

## Mettre à jour les questions ou les cours

1. Modifier les sources dans `BaseGOLABO`, puis lancer `Creation\construire.py` (comme pour WinDev).
2. Ici : `python outils\build_questions.py`
3. Augmenter les numéros `?v=` dans `index.html`.

Le suivi des élèves est lié au numéro de question (thème × 100 + ordre).

## Avant une mise en ligne (non faite)

- Créer un dépôt GitHub (nom prévu : `basegolabo`, à vérifier dans `outils\publier.ps1` et `outils\google_sheet.gs`).
- Ajouter les crédits des photos sous licence libre des cours, et vérifier l'origine des autres photos.
- Vérifier ce que l'établissement autorise pour les noms des élèves (RGPD).
