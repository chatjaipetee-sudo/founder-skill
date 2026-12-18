# Serveurs gratuits et agent permanent (18/12/2026)

Demande du fondateur : « utiliser l'offre des 96 Go de RAM de Google Colab ou d'autres, pour te mettre dans un serveur ou une VM gratuite en ligne ». Recherche en lecture seule, 3 angles, chacun relu par un contradicteur : 64 affirmations, 50 confirmées, 14 corrigées en partie, aucune réfutée. Les corrections sont reprises ici. Rien n'a été testé, aucun compte créé.

## Les « 96 Go »

- Aucune offre gratuite de 96 Go de mémoire n'existe dans les pages lues, chez Colab ou ailleurs.
- 96 Go, c'est la mémoire de la carte graphique NVIDIA RTX PRO 6000 (machines « G4 » de Google). Colab la propose, mais seulement contre des unités de calcul payées (environ 9 à 11 unités par heure selon un blog du 05/12/2026, non officiel).
- La FAQ de Colab ne chiffre jamais la mémoire : profil « standard » en gratuit, « haute mémoire » en payant.

## Machines gratuites (pages officielles)

| Service | Mémoire | Durée | Carte bancaire | Serveur permanent permis |
|---|---|---|---|---|
| Oracle Cloud Always Free | 2 processeurs Arm et 12 Go (compte resté gratuit), plus 2 machines de 1 Go ; régions Paris et Marseille | sans fin ; reprise si moins de 20 % d'usage pendant 7 jours ; places souvent saturées | oui (non débitée), une seule inscription par personne | oui (vraie machine) |
| Google Cloud | 1 micro-machine, 1 Go, 0,25 processeur | sans fin | oui | oui, mais seulement aux États-Unis |
| Kaggle | 30 Go (29 Go avec carte), 330 Go en TPU | 12 h par session (9 h en TPU), 30 h de carte par semaine | non | non (carnets) |
| Lightning AI | 16 Go | redémarre toutes les 4 heures | non | en partie |
| GitHub Codespaces | 8 à 128 Go | 120 heures-cœur par mois (60 h réelles sur 2 cœurs) | non | non (« production » interdite) |
| Hugging Face Spaces | 16 Go | création payante pour Gradio et Docker | non | non |
| Colab | non publiée | 12 h au plus | non | non (serveurs interdits) |

AWS et Azure n'ont pas de machine gratuite permanente : crédits d'essai seulement (AWS jusqu'à 200 $ sur 6 mois ; Azure 200 $ sur 30 jours). Essais Google (300 $, 90 jours) et Oracle (300 $, 30 jours) : à la fin, les machines payantes sont coupées puis effacées.

Petits hébergeurs pour un programme web (agent WhatsApp par exemple) : Railway (5 $ par mois pour rester allumé), Render (gratuit avec mise en veille après 15 minutes, 7 $ par mois allumé), Koyeb (carte exigée, 29 $ bloqués à l'inscription, pas de plafond de dépense), OVHcloud en France (VPS 4 Go à 4,57 € TTC par mois). Prix américains en dollars ; pages Scaleway non lues (erreur 403).

## Faire travailler Claude sans session ouverte (documentation Claude Code)

- Le modèle ne tourne pas sur la machine : Claude Code appelle le service d'Anthropic. Plus de mémoire ne rend pas Claude plus intelligent (déduction, non écrite mot pour mot).
- Une session cloud Claude Code tourne sur une machine d'Anthropic (4 processeurs, 16 Go, 30 Go de disque, indicatif), ordinateur fermé. Sa taille ne se choisit pas.
- Remote Control (`claude remote-control`) : Claude tourne sur sa propre machine, qui reste allumée, pilotée depuis l'application. Abonnement Pro, Max, Ultra, Team ou Enterprise ; pas de clé d'API.
- Tâches planifiées cloud : réglées sur claude.ai/code/routines, intervalle minimal 1 heure, 100 exécutions par heure et par compte, comptées dans le forfait, connexion GitHub requise.
- `claude -p` lance Claude sans écran ; avec `--bare`, il faut une clé d'API. `claude setup-token` crée un jeton d'un an pour les scripts (sans Remote Control).
- Conditions : l'abonnement est réservé à un usage ordinaire et individuel ; les conditions grand public (08/10/2025) interdisent l'accès automatisé par bot ou script, sauf clé d'API ou autorisation d'Anthropic. Un Claude qui attend les ordres du fondateur (Remote Control) est un usage normal. Un agent qui tourne seul en continu : passer par les tâches planifiées officielles ou une clé d'API (payante à l'usage, accord du fondateur).
- Prix (dollars, page tarifs) : Pro 20 $ par mois (17 $ en annuel), Max 100 $, Ultra 200 $.

## Décision du fondateur (18/12)

Il a choisi sa propre machine : son ancien PC sous Debian 13, nommé « cloud » (voir `gorosei/PASSATION.md`, section 7). Schéma voulu : iPhone, Tailscale, interface personnelle, Claude, mémoire persistante, agents de développement, de surveillance et de recherche, supervision du serveur.
