# Mission MonCloud247 (Agent24), donnée par le fondateur le 18/12/2026

Texte du fondateur, repris pour le Claude du serveur. Il prime sur les scripts de l'équipe pour le serveur.

## Infrastructure

- Serveur physique personnel : Intel Celeron N5095A, 16 Go de RAM, SSD 512 Go.
- Debian 13 minimal sans interface graphique, double démarrage Windows 11 / Debian.
- Nom du serveur : cloud. Administrateur : pilote. Compte de service prévu : cloud.
- Espace Linux : 120 Gio. Fuseau horaire : Europe/Paris.

## Objectif et architecture

Un cloud personnel disponible 24 h sur 24, pilotable depuis l'iPhone et le navigateur. Claude Code utilise l'abonnement Claude Max ; le serveur garde les données, la mémoire, les projets et les automatisations.

- Claude Code Remote Control : le cerveau.
- Agent24 : l'agent principal, qui coordonne à la demande les rôles administration, développement, recherche, automatisation, mémoire, surveillance, sécurité et sauvegardes, sans garder plusieurs agents actifs pour rien.
- Vigie : tableau de bord web. Tailscale : accès privé en HTTPS. SQLite : mémoire persistante. systemd : démarrage et reprise automatiques. Python : automatisations locales.
- Haiku par défaut pour économiser.

## Limites locales initiales

10 demandes par tranche de 5 heures, 30 par 24 heures, 150 par semaine ; 40 appels d'outils par 5 heures ; une seule session principale ; aucun appel IA inutile en période d'inactivité ; respecter les limites réelles de Claude Max ; aucune facturation supplémentaire.

## Mémoire

Conserver, après accord du fondateur, les décisions, préférences, projets et tâches en cours, dans `~/mon-agent-24/projets`. Jamais de secret dans la mémoire.

## Sécurité

Aucun accès public direct ; accès distant par Tailscale seulement ; aucun accès à la clé USB personnelle ; Windows préservé intégralement ; aucun formatage ni repartitionnement ; aucun accès administrateur autonome ; confirmation avant toute opération destructive, dépense ou communication externe.

## Première mission

Récupérer en lecture seule le kit préparé sous Windows (`C:\MonCloud247\Debian\` : `suite.sh`, `MonCloud247.py`, `SHA256SUMS`, partition `/dev/sda3`), le vérifier, l'installer. Puis vérifier réellement : Vigie, connexion officielle Claude Max, démarrage automatique d'Agent24, accès Tailscale depuis l'iPhone, mémoire persistante, quotas locaux, redémarrage automatique, disponibilité capot fermé. Proposer des améliorations adaptées au matériel. Une fonction n'est opérationnelle qu'une fois testée.

## Notes de l'équipe (18/12/2026)

- Le kit vient d'une conversation ChatGPT : l'équipe n'a vu qu'une partie de son code. Il doit être relu sur le serveur avant d'être lancé.
- `suite.sh` refuse de tourner tant que `/mnt/win` est monté : copier le kit, puis démonter.
- La Vigie de l'équipe (`gorosei/serveur/interface.sh`) utilise aussi le port 8765 : ne pas l'installer en plus du kit. Un seul tableau de bord.
- `installer.sh` de l'équipe a déjà désactivé la mise en veille (couvercle compris, après redémarrage) et activé le maintien de session (linger) pour pilote.
- Conditions d'Anthropic : l'abonnement sert à un usage où le fondateur donne les ordres (Remote Control). Une surveillance ne doit pas appeler Claude seule : elle prévient le fondateur.
