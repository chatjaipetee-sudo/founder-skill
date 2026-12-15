# Source du skill pdf

- Dépôt : https://github.com/anthropics/skills
- Commit : c82f95bc9d46711013adb11f692bcd915f559ce0
- Licence : Apache-2.0 (LICENSE.txt de chaque dossier ; le dépôt n'a pas de LICENSE racine)
- Date : 2026-12-15
- Statut Maison Vitura : (1) opérationnel : skill installé, sans compte ni clé
- Coût : gratuit (Apache-2.0). Outils libres utilisés par certaines étapes : Python et LibreOffice, non installés
- Origine : anthropics/skills (dépôt lié depuis claude.com/blog/skills)
- Fichiers copiés : FORMS.md LICENSE.txt REFERENCE.md SKILL.md
- Éléments non copiés (dossier du skill) : scripts/check_bounding_boxes.py scripts/check_fillable_fields.py scripts/convert_pdf_to_images.py scripts/create_validation_image.py scripts/extract_form_field_info.py scripts/extract_form_structure.py scripts/fill_fillable_fields.py scripts/fill_pdf_form_with_annotations.py
- Éléments non copiés (racine du dépôt) : dossier scripts/ non copié (code exécutable : soffice.py écrit une petite bibliothèque dans le dossier temporaire et la charge ; accept_changes.py lance LibreOffice) ; .claude-plugin/, .git
- Note ajoutée en tête du texte : Scripts Python du dossier scripts/ non copiés : les étapes qui les appellent (dépaquetage, empaquetage, validation, formulaires PDF) ne sont pas disponibles. À demander après relecture.
