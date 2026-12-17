# Reel « Les 5 plugins à installer dans Claude Code » (17/12/2026)

Source : vidéo envoyée par le fondateur (17/12/2026), sans texte. Enregistrement de 43 secondes, 720 × 1280, avec une voix qui n'a pas été transcrite (aucun outil de transcription disponible ici). Le créateur n'est pas nommé ici.

## Ce que dit le Reel (5 outils)

1. **FreeLLMAPI** (github.com/tashfeenahmed/freellmapi) : « 7,4 milliards de tokens gratuits par mois », 34 fournisseurs, un point d'accès compatible OpenAI, bascule automatique entre les fournisseurs. Usage affiché : « expérimentation personnelle ».
2. **Lemo Opuscar** (lemomo-ai/lemo-opuscar) : une boîte à outils de styles de films faits en code, 99 styles, avec un modèle de rendu.
3. **Ponytail** : économie de tokens. Déjà installé.
4. **SkillSpector** (NVIDIA/SkillSpector) : scanner de sécurité des skills (injection de prompt, exfiltration de données, chaîne d'approvisionnement).
5. **PlugKit** (plugkit.co, site affiché dans le Reel) : publie et répond à vos commentaires sur les réseaux (Instagram, Facebook, TikTok, YouTube, X, LinkedIn, Bluesky).

## Décisions

| Outil | Verdict | Raison |
|---|---|---|
| FreeLLMAPI | Refusé, ne pas rouvrir (G-154) | Relais vers d'autres fournisseurs d'IA avec bascule automatique : même motif qu'OmniRoute (G-006). Dépôt non ouvert. |
| Lemo Opuscar | À évaluer, non copié (G-153) | Licences réparties par fichier : la documentation et les styles sont en CC BY-NC 4.0, donc usage non commercial. Rendu long (30 à 60 minutes par film), outils locaux (Node, ffmpeg, Python). Films faits en code : hors priorité. |
| Ponytail | Déjà installé (G-003, G-078) | Rien à faire. |
| SkillSpector | Skill installé (G-152) | Skill `skill-inspector`, Apache-2.0, dépôt NVIDIA. Le scanner (Python) n'est pas installé. Les fichiers de test malveillants du dépôt ne sont pas copiés. |
| PlugKit | Refusé (G-155) | Publier et répondre aux commentaires sans relecture est un envoi par Claude (règle 1). Demande un compte et des clés. Dépôt non ouvert. |

## Demande du fondateur : « pareil pour Open Generative AI »

- Dépôt vérifié et téléchargé en lecture seule : Anil-matcha/open-higgsfield-ai, commit 21cf0fe, licence MIT.
- C'est une application (Next.js et Electron), pas un skill. Rien n'est installé.
- Mode local : un ordinateur avec carte graphique. Mode en ligne : un compte MuAPI à crédits, payant. Aucun compte n'est créé ici.
- Il se dit « sans filtre de contenu » : non pour les clients.
- Registre G-095 : à évaluer. Accord requis pour l'installer.

## Limites

- Le son n'a pas été transcrit. L'analyse s'appuie sur le texte affiché à l'écran.
- Les chiffres (tokens, fournisseurs, étoiles) ne sont pas vérifiés ici.

## Dépôts lus en lecture seule

- `NVIDIA/SkillSpector` (commit 9b16090) : un skill copié.
- `lemomo-ai/lemo-opuscar` (commit 439b98a) : rien copié.
- `Anil-matcha/open-higgsfield-ai` (commit 21cf0fe) : rien installé.
- FreeLLMAPI et PlugKit : dépôts non ouverts (refusés).

## Suite

Une décision du fondateur : Open Generative AI et Lemo Opuscar, installation locale (ordinateur avec carte graphique) ou seulement le dépôt téléchargé ?
