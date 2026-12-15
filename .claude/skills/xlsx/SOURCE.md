# Source du skill xlsx

- Dépôt : https://github.com/anthropics/skills
- Commit : c82f95bc9d46711013adb11f692bcd915f559ce0
- Licence : Apache-2.0 (LICENSE.txt de chaque dossier ; le dépôt n'a pas de LICENSE racine)
- Date : 2026-12-15
- Statut Maison Vitura : (1) opérationnel : skill installé, sans compte ni clé
- Coût : gratuit (Apache-2.0). Outils libres utilisés par certaines étapes : Python et LibreOffice, non installés
- Origine : anthropics/skills (dépôt lié depuis claude.com/blog/skills)
- Fichiers copiés : LICENSE.txt SKILL.md
- Éléments non copiés (dossier du skill) : scripts/office/helpers/__init__.py scripts/office/helpers/pptx_chart.py scripts/office/helpers/pptx_slide.py scripts/office/helpers/pptx_theme.py scripts/office/schemas/ISO-IEC29500-4_2016/dml-chart.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-chartDrawing.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-diagram.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-lockedCanvas.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-main.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-picture.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-spreadsheetDrawing.xsd scripts/office/schemas/ISO-IEC29500-4_2016/dml-wordprocessingDrawing.xsd scripts/office/schemas/ISO-IEC29500-4_2016/pml.xsd scripts/office/schemas/ISO-IEC29500-4_2016/shared-additionalCharacteristics.xsd scripts/office/schemas/ISO-IEC29500-4_2016/shared-bibliography.xsd … (51 fichiers au total)
- Éléments non copiés (racine du dépôt) : dossier scripts/ non copié (code exécutable : soffice.py écrit une petite bibliothèque dans le dossier temporaire et la charge ; accept_changes.py lance LibreOffice) ; .claude-plugin/, .git
- Note ajoutée en tête du texte : Scripts Python du dossier scripts/ non copiés : les étapes qui les appellent (dépaquetage, empaquetage, validation, formulaires PDF) ne sont pas disponibles. À demander après relecture.
