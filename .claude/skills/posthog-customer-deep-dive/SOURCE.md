# SOURCE

- Dépôt : https://github.com/PostHog/skills
- Dépôt officiel : oui (vérifié : posthog.com/docs/skills renvoie vers l'organisation PostHog ; ce dépôt est rangé sous cette organisation GitHub)
- Commit : cc3d8ef689ea17760c55344b3d1bca278d9be3b2
- Licence : MIT (fichier LICENSE du dépôt)
- Registre : G-070
- Statut : (4) connexion non activée par règle : les skills supposent un compte PostHog et des données client ; le README les réserve aux salariés PostHog ; rien n'est connecté
- Coût : gratuit limité : 1 000 000 d'événements d'analyse produit par mois, 5 000 enregistrements de session, sans carte bancaire ; au-delà, paiement à l'usage, base 0 USD par mois (https://posthog.com/pricing)
- Date : 2026-12-15
- Chemin d'origine : skills/team/onboarding/posthog-customer-deep-dive/
- Fichiers copiés : README.md, SKILL.md, config.md, references/agent-briefs.md, references/data-rules.md, references/levers.md, references/mode-call-prep.md, references/mode-email.md, references/queries-account.md, references/queries-money.md, references/queries-products.md, references/site-scan.md, references/voice.md
- Éléments non copiés : skills/team/customer-success/impersonation-toolkit (usurpation de compte client, refusée par la règle de la PASSATION section 3), scripts/, spec/, manifestes .claude-plugin/ et plugin.json, assets/settings.local.json, README.md, LICENSE
- Étape payante ou à clé (texte d'origine, non exécutée) : « **Every other HTTP call**, such as a PostHog REST endpoint `phq.py` does not cover: build the JSON in Python inside a single-quoted heredoc (`python3 << 'PYEOF'`), write it to a file, send with `curl --data @file`. Bash  »
- Étape payante ou à clé (texte d'origine, non exécutée) : « Probe before asking, confirm before writing. In one pass: check the tool list for the PostHog exec gateway; check the env for `POSTHOG_PERSONAL_API_KEY` and `POSTHOG_PERSONAL_API_KEY_EU`; check the tool list for each opt »
