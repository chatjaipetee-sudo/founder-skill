---
name: whatsapp-agentkit
description: Prépare un agent WhatsApp qui répond aux personnes qui écrivent en premier à un commerce (kit AgentKit d'Enrique Rocha, MIT). Installé, non connecté, sans compte, sans clé et sans serveur. A utiliser quand le fondateur demande de préparer, régler ou mettre en ligne un agent WhatsApp. Rien n'est mis en ligne sans son accord écrit.
---

# Agent WhatsApp (AgentKit)

Skill d'emballage écrit par Gorosei autour du kit `whatsapp-agentkit` (Enrique Rocha, MIT). Le texte d'origine est dans `references/agentkit-instructions.md`, en espagnol, copié tel quel. **Ce fichier passe avant lui.** En cas de désaccord, on suit ce fichier, puis `CLAUDE.md`.

## Ce que fait l'agent

- Il répond tout seul aux personnes qui écrivent **en premier** au numéro WhatsApp d'un commerce : questions fréquentes, rendez-vous, commandes, suivi.
- Il n'écrit jamais le premier. Hors de la fenêtre de 24 heures après le dernier message du client, WhatsApp n'accepte que des modèles de message approuvés, et il faut l'accord préalable de la personne.
- Il tourne sur un serveur, avec l'API de Claude pour les réponses et l'API officielle de WhatsApp (par Zernio, ou par Meta Cloud API en direct).

## État

Installé, non connecté. Aucun compte, aucune clé, aucun serveur, aucun numéro. Rien n'a été lancé.

## Règles Gorosei (elles passent avant le kit)

1. **Aucun message à l'initiative de l'agent.** Pas de prospection, pas d'envoi en masse, pas de relance automatique. Les refus G-033 et G-034 restent en place.
2. **Aucune mise en ligne sans accord écrit du fondateur.** Un agent en ligne répond sans relecture : c'est une exception à la règle 1 de `CLAUDE.md`, à écrire dans `CLAUDE.md` avant toute mise en ligne.
3. **Aucune clé dans la conversation ni dans le dépôt.** Le kit propose de coller les clés dans le chat : ne pas le faire. Le fondateur les saisit lui-même dans les variables de l'hébergeur, ou dans le formulaire sécurisé.
4. **Rien n'est lancé sans accord** : ni `pip install`, ni `docker`, ni `uvicorn`, ni déploiement. Les fichiers `start.sh`, `scripts/audit.py` et `.claude/settings.local.json` du kit ne sont pas copiés.
5. **Ne jamais exécuter dans ce dépôt les commandes git du kit** (`git remote remove origin`, `rm -rf .git`, `git init`, envoi vers un autre dépôt). Elles sont écrites pour un clone du kit sur un ordinateur.
6. **Parler au fondateur en français, en le vouvoyant.** Le kit dit de parler espagnol : ne pas le suivre sur ce point. Une question à la fois.
7. **L'agent se présente comme un assistant automatique** du commerce. Pas de prénom de personne inventé, pas de faux humain. Il n'invente ni prix, ni délai, ni résultat : sans information, il passe la main à une personne.
8. **Données personnelles.** Le code du kit écrit les numéros et les messages dans les journaux du serveur : les masquer avant une mise en ligne. Ce qui est conservé, et combien de temps, se cadre avec le fondateur.
9. **Où va le code généré.** Pas à la racine de ce dépôt, qui est public. Pour un essai : un dossier à part, sans `.env`, sans données de clients, et sans tiret long dans les `.py`, `.md`, `.json` et `.txt` (test du dépôt). Pour une mise en ligne : un dépôt privé à part, créé par le fondateur.

## Ce qu'il faut pour une mise en ligne

Tout passe par le fondateur. Les coûts sont annoncés par le kit ou par les sites, à vérifier avant de s'engager.

| Besoin | Qui | Coût annoncé |
|---|---|---|
| Clé API Anthropic | le fondateur | payante à l'usage, distincte du forfait Claude |
| Compte WhatsApp : Zernio ou Meta Cloud API | le fondateur | Zernio : 2 premiers comptes gratuits (zernio.com) ; Meta : frais par message selon sa grille |
| Numéro WhatsApp Business réservé à l'agent | le fondateur | selon l'opérateur, ou quelques dollars par mois chez Zernio |
| Hébergement (Railway dans le kit) | le fondateur | 5 $ par mois après un crédit d'essai, selon le kit |

Le lien `zernio.link/enrique-rocha` du kit est un lien au nom de l'auteur. Le site officiel est zernio.com.

## Déroulé (les 5 phases du kit, adaptées)

1. **Entretien** : les 10 questions du kit sur le commerce, une à la fois, en français. Les questions 8 et 10 (les clés) sont remplacées par la règle 3.
2. **Génération** : les fichiers de l'agent, dans le dossier d'essai (règle 9).
3. **Essai sans WhatsApp** : le simulateur du kit appelle l'API de Claude, donc il demande une clé. Sans clé, on relit le texte de l'agent et on joue la conversation dans le chat.
4. **Mise en ligne** : seulement après l'accord écrit (règle 2). Le fondateur crée les comptes et saisit les clés. On lui dit exactement où toucher.
5. **Suivi** : relire les premières conversations avec le fondateur, puis corriger le texte de l'agent.

## Fichiers

- `references/agentkit-instructions.md` : les instructions complètes du kit, modèles de code compris.
- `references/build-agent.md` : la commande d'origine `/build-agent`.
- `references/env.example` : les noms des variables attendues, sans aucune valeur.
- `LICENSE` et `NOTICE` : licence MIT et mention de l'auteur, à conserver.
