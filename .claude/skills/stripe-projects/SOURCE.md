# SOURCE

- Dépôt : https://github.com/stripe/ai
- Dépôt officiel : oui (propriétaire stripe, README du dépôt et page Stripe sur le codage agentique, qui installe depuis ce dépôt)
- Commit : 43ac9d1a33de484379ccd7fd9700fc38060667b4
- Licence : MIT (Copyright 2024-2025 Stripe)
- Registre : G-042 (Stripe)
- Statut : (4) connexion non activée par règle : paiement et compte Stripe
- Date : 2026-12-15
- Fichiers copiés : SKILL.md, references/stripe-projects-cli.md
- Éléments non copiés : providers/claude/plugin/hooks/hooks.json (hooks Node du plugin : retours Stripe et aide CLI ; aucune commande manuelle nécessaire), providers/claude/plugin/.mcp.json (serveur MCP distant https://mcp.stripe.com, OAuth sur un compte Stripe : non configuré), plugin.json, skills/README.md, dossiers scripts.
- Mise en garde : aucun compte, aucune clé et aucun connecteur Stripe ne sont configurés. Tout paiement ou toute facturation réelle relève d'un accord explicite du fondateur (PASSATION, règle 7).
- Peut toucher à de l'argent ou à des identifiants : accord explicite du fondateur et aucune clé collée dans le chat (CLAUDE.md règles 4 et 5).
- Modification : une note « Coût (note Gorosei) » a été insérée juste après le frontmatter de SKILL.md. Le reste du texte est inchangé.
- Coût : lecture gratuite ; frais Stripe par transaction réussie (https://stripe.com/pricing, en dollars américains : 2,9 % + 0,30 $ pour les cartes nationales), sans frais d'installation.
- Modification (15/12/2026) : bloc `allowed-tools` retiré du frontmatter. Il pré-autorisait des commandes de paiement ou d'installation sans accord du fondateur ; chaque commande reste soumise à son accord.
