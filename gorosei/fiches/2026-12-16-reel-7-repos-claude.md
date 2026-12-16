# Reel « Ces 7 repos GitHub rendent Claude 10 fois meilleur » (16/12/2026)

Source : vidéo envoyée par le fondateur, sans texte. C'est un enregistrement d'écran du téléphone : 53 secondes, 592 × 1280, son présent. Compte public du créateur : non cité.

## Ce que dit le Reel

Sept dépôts GitHub, présentés un par un pour être installés dans Claude Code. Chacun a son écran : nom, phrase d'accroche, compteur d'étoiles (animé dans la vidéo) et commande d'installation.

1. **obra/superpowers** : « une méthode complète de skills pour coder avec Claude ». Commande affichée : `/plugin install superpowers`.
2. **affaan-m/ECC** : « agents, skills, mémoire et sécurité : le kit complet pour Claude Code ». Commande affichée : `npx ecc-…`.
3. **multica-ai/andrej-karpathy-skills** : « un seul fichier CLAUDE.md, tiré des conseils d'Andrej Karpathy ». Quatre règles : réfléchir avant de coder, la simplicité d'abord, des changements chirurgicaux, avancer vers le but.
4. **anthropics/skills** : « le dépôt public des skills d'agents, par Anthropic ». Commande affichée : `/plugin install document-skills@anthropic-agent-skills` (Word, PowerPoint, Excel).
5. **nextlevelbuilder/ui-ux-pro-max-skill** : « le goût du design pour chaque interface que Claude construit ». Démonstration avant / après.
6. **thedotmack/claude-mem** : « la mémoire de ton projet, d'une session à l'autre ». Démonstration : la session du vendredi reprend le contexte de celle du lundi.
7. **heygen-com/hyperframes** : « tu écris du HTML, il en fait une vidéo. Fait pour les agents ». Démonstration : du code HTML rendu en vidéo.

Fin du Reel : « Commente REPOS » pour recevoir la liste.

Le titre promet « 10 fois meilleur ». Aucun chiffre ne le démontre dans la vidéo. Les compteurs d'étoiles sont animés : ils ne sont pas vérifiés ici. Les noms des dépôts viennent de la vidéo.

## Ce qui est déjà chez nous

| Repo | Statut | Registre |
|---|---|---|
| obra/superpowers | installé | G-077 |
| anthropics/skills | installé en partie (docx, pdf, pptx, xlsx) | G-079 |
| ui-ux-pro-max-skill | installé | G-089 |
| claude-mem | installé, non connecté | G-081 |
| hyperframes | installé (vidéo par code, hors priorité) | G-054 |

## Ce qui est nouveau

- **ECC (affaan-m/ECC)** : licence MIT (fichier LICENSE lu, commit bf100d5). 1 092 fichiers SKILL.md, plus des hooks, une configuration MCP (`.mcp.json`) et des manifestes de plugins pour plusieurs outils. Rien n'est copié : installer tout le kit ajouterait plus de mille skills à l'Arsenal. Il faut un sous-ensemble choisi par le fondateur, et les hooks, la configuration MCP et les réglages restent exclus. Registre G-145.
- **Karpathy (multica-ai/andrej-karpathy-skills)** : un SKILL.md (skills/karpathy-guidelines), un CLAUDE.md et des fichiers Cursor (commit 2c60614). Le README annonce MIT, mais le dépôt n'a pas de fichier LICENSE : la licence n'est pas vérifiable, donc rien n'est copié sans accord. Option : une version écrite par nous, à valider. Registre G-146.

## Ce qui n'est pas repris

- Le mécanisme « commente REPOS, reçois la liste en DM » : c'est une réponse automatique en messages privés. Même motif que G-097, rejeté.
- Les commandes d'installation (`npx`, `/plugin install`) : rien n'est lancé. L'installation passe par le protocole de la règle 6 de CLAUDE.md.

## Limites

- Le son (la voix) n'a pas été transcrit : aucun outil de transcription disponible ici. L'analyse s'appuie sur le texte affiché à l'écran.
- Les chiffres d'étoiles et l'affirmation « 10 fois meilleur » ne sont pas vérifiés.

## Dépôts lus en lecture seule

- `affaan-m/ECC` (commit bf100d5) : aucun skill copié, rien exécuté.
- `multica-ai/andrej-karpathy-skills` (commit 2c60614) : aucun skill copié, rien exécuté.

## Suite

Deux décisions du fondateur :
1. ECC : quel sous-ensemble installer, ou rien ?
2. Karpathy : accord pour une version écrite par nous des règles, ou rien ?
