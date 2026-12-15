# SOURCE

- Dépôt : https://github.com/resend/resend-skills
- Dépôt officiel : oui (vérifié : resend.com/agent-skills présente ces skills comme les Agent Skills de Resend et mentionne ce dépôt (texte), l'organisation resend étant liée depuis le site)
- Commit : 4f0679428de07441a0a7da24f0169a5cfa60843f
- Licence : MIT (fichier LICENSE du dépôt)
- Registre : G-069
- Statut : (4) connexion non activée par règle : sans clé RESEND_API_KEY rien ne part ; l'envoi reste soumis à accord au cas par cas (PASSATION, décision « Envoyer les emails » et règle 1 du CLAUDE.md) ; aucun envoi n'a été fait
- Coût : gratuit limité : plan Free à 0 USD, 3 000 e-mails par mois, 100 par jour, 3 domaines ; plan Pro à 20 USD par mois (50 000 e-mails) (https://resend.com/pricing)
- Date : 2026-12-15
- Chemin d'origine : skills/react-email/
- Fichiers copiés : SKILL.md, references/COMPONENTS.md, references/EDITOR.md, references/I18N.md, references/PATTERNS.md, references/SENDING.md, references/STYLING.md
- Éléments non copiés : mcp.json et plugin.json (serveur MCP à connexion OAuth, non configuré), .cursor-plugin/, .grok-plugin/, AGENTS.md, CLAUDE.md, skill-evals/, assets/, LICENSE, README.md
- Étape payante ou à clé (texte d'origine, non exécutée) : « const resend = new Resend(process.env.RESEND_API_KEY); »
- Étape payante ou à clé (texte d'origine, non exécutée) : « | `email resend setup` | Connect the CLI to your Resend account via API key | »
