# Source de la copie

- Skill : n8n-error-handling-official
- Dépôt : https://github.com/n8n-io/skills
- Commit : 626f50fdf2934116eea2c5469339e03d2d524e83
- Licence : Apache License 2.0 (fichier LICENSE du dépôt)
- Date : 2026-12-15
- Méthode : clone superficiel (--depth 1) dans un dossier neuf ; aucun fichier cloné n'a été exécuté ; copie du texte uniquement.
- Statut Gorosei : (1) opérationnel
- Coût : gratuit (skills). Étape payante pour agir sur une instance : voir G-047 (forfait Starter à partir de 20 € par mois en facturation annuelle, n8n.io/pricing).
- Fichiers copiés :
  - SKILL.md
  - references/API_WORKFLOWS.md
  - references/ERROR_WORKFLOWS.md
  - references/NODE_ERROR_OUTPUTS.md
  - references/RESPONSE_SHAPES.md
  - references/examples/validation-subworkflow-usage.ts
  - references/examples/validation-subworkflow.ts
- Éléments non copiés : hooks/ (scripts de démarrage et de validation), .claude-plugin/ (plugin.json, marketplace.json), .mcp.json (serveur MCP lié à une instance : non configuré), package.json, pnpm-lock.yaml, tests/, scripts .sh et .js hors références.
- Adaptations : Note de coût ajoutée en tête de chaque SKILL.md. Les exemples .ts de references/ sont copiés comme texte, non exécutés. Le skill using-n8n-skills-official mentionne un hook de démarrage du plugin, non copié : il ne se charge pas seul sans le plugin.
