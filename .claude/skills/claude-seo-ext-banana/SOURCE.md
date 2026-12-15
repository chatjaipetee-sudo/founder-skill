# SOURCE

- Dépôt : https://github.com/AgriciDaniel/claude-seo
- Dépôt officiel : oui (vérifié : agricidaniel.com présente claude-seo comme projet phare et renvoie vers ce dépôt)
- Commit : 56bf97ddef1c700f92da6c7b2b1662ac77bd261b
- Licence : MIT (fichier LICENSE du dépôt)
- Registre : G-071
- Statut : (4) connexion non activée par règle : l'extension « banana » appelle un service à clé ou payant ; rien n'est configuré
- Coût : payant ou à clé selon le service de l'extension « banana » (tarif non vérifié)
- Date : 2026-12-15
- Chemin d'origine : extensions/banana/skills/seo-image-gen/
- Modification : dossier et champ name renommés en claude-seo-ext-banana (nom d'origine : seo-image-gen) pour éviter un doublon ; contenu inchangé.
- Fichiers copiés : LICENSE.txt, SKILL.md
- Éléments non copiés : scripts/ (Python), hooks/ (hooks.json : garde Python, non installé), agents/, extensions/ (installeurs à part), install.sh, install.ps1, uninstall.*, pyproject.toml, requirements*.txt, uv.lock, tests/, data/, schema/, assets/, manifestes .claude-plugin/ et .codex-plugin/ ; installeur de l'extension (install.sh, install.ps1)
- Étape payante ou à clé (texte d'origine, non exécutée) : « | MCP not configured | Run `./extensions/banana/install.sh` or pipe `GOOGLE_AI_API_KEY` to `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run --extension banana setup_mcp.py --key-stdin` | »
- Étape payante ou à clé (texte d'origine, non exécutée) : « | API key invalid | New key at https://aistudio.google.com/apikey | »
