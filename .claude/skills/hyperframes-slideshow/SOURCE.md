# Source de la copie

- Skill : hyperframes-slideshow
- Dépôt : https://github.com/heygen-com/hyperframes
- Commit : 47ee4b3af2f5bef4570f4dd3f4d05de6ced68113
- Licence : Apache License 2.0 (fichier LICENSE du dépôt)
- Date : 2026-12-15
- Méthode : clone superficiel (--depth 1) dans un dossier neuf ; aucun fichier cloné n'a été exécuté ; copie du texte uniquement.
- Statut Gorosei : (1) opérationnel
- Coût : gratuit en local (moteur, CLI, skills ; Node 22 et FFmpeg requis). Étapes payantes : rendu cloud HeyGen et Studio Pro (25 $ par mois pour 25 000 crédits ; plan gratuit à 5 000 crédits : hyperframes.studio).
- Fichiers copiés :
  - SKILL.md
  - references/standalone-harness.md
- Éléments non copiés : scripts/ et fichiers .mjs, .js, .py, .sh, hooks, assets/ et médias (polices, images, audio), registry/blocks/ (blocs récupérés à la demande par hyperframes-registry), skills/reverse-any-video (reproduit des vidéos existantes : décision de la passation, section 3, G-011 refusé), skills/community/agent-wrapped (lit l'historique local des agents, binaires), .claude/ et .agents/ (skills des contributeurs), plugin.json, marketplace.
- Adaptations : hyperframes-cli : section feedback et references/feedback.md retirés (envoi automatique de retours à HeyGen). hyperframes-registry : commandes de retour (search-miss) retirées. hyperframes-media-use : télémétrie PostHog des scripts (non copiés) ; désactivation par DO_NOT_TRACK=1 ou HYPERFRAMES_NO_TELEMETRY=1. Note de coût ajoutée à chaque skill.
