# Source de la copie

- Skill : whatsapp-agentkit. Le fichier SKILL.md est écrit par Gorosei. Les fichiers de `references/`, LICENSE et NOTICE sont copiés du kit, tels quels.
- Dépôt : https://github.com/Hainrixz/whatsapp-agentkit (selon le dernier commit, le compte de l'auteur s'appelle maintenant soyenriquerocha)
- Commit : 77530bdb6e72bd49d72f0bb508b254119b7ca20a (09/12/2026), clone superficiel en lecture seule
- Licence : MIT, Copyright (c) 2026 Enrique Rocha (LICENSE lu). NOTICE conservé, comme le demande l'auteur.
- Date : 2026-12-18
- Statut Gorosei : installé (non connecté). Aucun compte, aucune clé, aucun serveur. Rien n'a été exécuté.
- Demande : fondateur, 18/12/2026 (capture du dépôt, « tu l'installes d'abord »).
- Fichiers copiés : le CLAUDE.md du kit, renommé `references/agentkit-instructions.md` pour ne pas être chargé comme règles du projet ; `.claude/commands/build-agent.md` ; `.env.example`, renommé `references/env.example` ; LICENSE ; NOTICE.
- Fichiers non copiés : `.claude/settings.local.json` (il pré-autorise pip install, docker, git et python) ; `start.sh` ; `scripts/audit.py` ; `docs/` ; `README.md` ; `.gitignore` ; `knowledge/`.

## Contrôle de sécurité

Méthode du skill `skill-inspector`, en lecture manuelle. Le scanner SkillSpector n'est pas installé : la confiance est donc plus faible qu'avec lui. Verdict : CAUTION.

- Pas de hook, pas de serveur MCP. Pas d'exécution dynamique ni de sous-processus dans les modèles de code.
- Le serveur généré a trois points d'entrée : `GET /`, `GET /webhook` et `POST /webhook` (signature vérifiée).
- Sorties réseau du code généré : l'API de Zernio ou de Meta, et l'API d'Anthropic. Aucun autre domaine trouvé.
- Comportement sensible, documenté et borné : l'agent envoie des messages WhatsApp sans relecture, mais seulement en réponse à une personne qui vient d'écrire.
- Le kit demande de coller les clés dans le chat : interdit ici (SKILL.md, règle 3).
- Journaux : les numéros et les messages sont écrits en clair. À masquer avant une mise en ligne.
- Caractères invisibles : NOTICE contient 90 caractères invisibles (U+200B, U+200C, U+2060). C'est le filigrane déclaré par l'auteur (« marca-agua »). Décodé, il donne l'identifiant visible `er-22634c3d`. Aucune consigne cachée. Les autres fichiers copiés n'en contiennent pas.
- `zernio.link/enrique-rocha` : lien au nom de l'auteur (parrainage probable, non vérifié). Le code généré appelle `https://zernio.com/api/v1`. Un commentaire de `references/env.example` cite par erreur le lien de l'auteur comme adresse par défaut de l'API.

## Coûts annoncés (à vérifier avant de s'engager)

- Kit : gratuit.
- Zernio : 2 premiers comptes connectés gratuits, sans carte (zernio.com, lu le 18/12/2026). Numéro fourni par Zernio : 2 ou 3 $ par mois selon la page.
- API Anthropic : payante à l'usage.
- Hébergement Railway : 5 $ par mois après un crédit d'essai (selon le kit).
- Meta : frais par message selon sa grille.
