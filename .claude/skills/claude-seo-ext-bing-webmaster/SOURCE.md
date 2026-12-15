# SOURCE

- Dépôt : https://github.com/AgriciDaniel/claude-seo
- Dépôt officiel : oui (vérifié : agricidaniel.com présente claude-seo comme projet phare et renvoie vers ce dépôt)
- Commit : 56bf97ddef1c700f92da6c7b2b1662ac77bd261b
- Licence : MIT (fichier LICENSE du dépôt)
- Registre : G-071
- Statut : (4) connexion non activée par règle : l'extension « bing-webmaster » appelle un service à clé ou payant ; rien n'est configuré
- Coût : payant ou à clé selon le service de l'extension « bing-webmaster » (tarif non vérifié)
- Date : 2026-12-15
- Chemin d'origine : extensions/bing-webmaster/skills/seo-bing/
- Modification : dossier et champ name renommés en claude-seo-ext-bing-webmaster (nom d'origine : seo-bing) pour éviter un doublon ; contenu inchangé.
- Fichiers copiés : SKILL.md
- Éléments non copiés : scripts/ (Python), hooks/ (hooks.json : garde Python, non installé), agents/, extensions/ (installeurs à part), install.sh, install.ps1, uninstall.*, pyproject.toml, requirements*.txt, uv.lock, tests/, data/, schema/, assets/, manifestes .claude-plugin/ et .codex-plugin/ ; installeur de l'extension (install.sh, install.ps1)
- Étape payante ou à clé (texte d'origine, non exécutée) : « compatibility: "Requires BING_WEBMASTER_API_KEY and (optionally) INDEXNOW_KEY in ~/.config/claude-seo/bing-webmaster.json (or $CLAUDE_SEO_PROFILE_DIR/bing-webmaster.json; env vars override). The skill ships with the clau »
- Étape payante ou à clé (texte d'origine, non exécutée) : « from the plugin or repository folder. It writes `BING_WEBMASTER_API_KEY`, »
