# Le serveur du Gorosei

Le serveur est l'ancien PC du fondateur, sous Debian 13 (nom « cloud », compte « pilote »). Claude y travaille avec l'équipe ; le fondateur le pilote depuis l'iPhone.

## installer.sh

Prépare le serveur en une fois : paquets de base, commande `claude` accessible partout, Claude Code (installateur officiel), dépôt du Gorosei dans `~/founder-skill`, tests du dépôt, plus de mise en veille (même couvercle fermé). Il se relance sans risque. Il ne demande aucune clé et ne connecte aucun compte. Tout ce qu'il affiche est gardé dans `~/installation-gorosei.log`.

Testé le 18/12/2026 dans la session de l'équipe, avec un compte ordinaire et les commandes d'administration simulées : deux passages complets, tests du dépôt OK, refus de tourner en administrateur. Non testé sur le vrai serveur.

### Le mettre sur une clé USB depuis l'iPhone

1. Ouvrir dans Safari : https://github.com/chatjaipetee-sudo/founder-skill/raw/claude/founder-skill-installer-gadcwh/gorosei/serveur/installer.sh
2. Toucher le bouton Partager, puis « Enregistrer dans Fichiers », et choisir la clé USB.

### Le lancer sur le serveur

Brancher la clé, puis taper :

```
sudo mount /dev/sdb1 /mnt
bash /mnt/installer*
```

Si la première ligne échoue, taper `lsblk` : la clé est la ligne de sa taille (par exemple 116,1G) ; remplacer `sdb1` par son nom.

Ensuite : `cd founder-skill`, puis `claude` pour connecter le compte. Le code de connexion se tape sur le serveur, jamais dans une conversation.

## La Vigie de l'équipe : en réserve

Le fondateur a choisi son kit MonCloud247 (`MISSION-MONCLOUD247.md`). `interface.sh`, `tailscale.sh` et `vigie/` restent en réserve, non corrigés après relecture (`RELECTURE-VIGIE.md`) : ne pas les installer en l'état.

## À venir (sur accord du fondateur)

Le kit du schéma du 18/12 : orchestrateur, surveillance, tâches programmées, tableau de bord privé par Tailscale, alertes vers l'iPhone, démarrage automatique de `claude remote-control`. La surveillance prévient le fondateur ; elle n'appelle pas Claude toute seule (conditions d'Anthropic).
