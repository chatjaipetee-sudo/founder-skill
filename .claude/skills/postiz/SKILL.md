---
name: postiz-planning
description: Prépare un calendrier de publications en brouillon pour les réseaux sociaux (texte, date, visuel à fournir, statut à valider). N'envoie, ne publie et ne connecte rien, aucun compte réseau ni outil de planification n'étant relié. À utiliser quand le fondateur veut planifier des publications.
---

# Calendrier de publications en brouillon

Ce skill prépare un calendrier. Il ne publie jamais. Il a été écrit par le Gorosei, sans copier de code ni de texte (voir SOURCE.md).

## Règles du Gorosei (non négociables)

1. Aucune connexion à Postiz, à un réseau social ou à un outil de planification. Aucun jeton, aucune clé, aucun compte.
2. Aucune publication, aucun envoi, aucune programmation automatique. Le fondateur publie lui-même, à la main, après relecture.
3. Le texte de chaque publication vient du fondateur ou du client, ou est écrit par Claude pour être relu. Aucun chiffre, avis ou résultat inventé. Un fait sans source est marqué « à vérifier ».
4. Référence fonctionnelle : la planification de Postiz, projet open source sous licence AGPL-3.0 selon postiz.com. Le registre (G-056) refuse Postiz pour un usage qui publie à la place du fondateur. Ce skill reste dans l'usage « sans envoi ».

## Coût et étape payante

- Ce skill est gratuit : il n'utilise aucun service Postiz.
- Postiz (outil) : version cloud payante à partir de 29 $ par mois (plan Standard, https://postiz.com/pricing, devise non indiquée), avec un essai gratuit de 7 jours. Version auto-hébergée : le logiciel est ouvert (AGPL-3.0) et seul le serveur est à payer (https://postiz.com).
- Étape payante, interdite à ce skill : tout abonnement Postiz. Ne jamais en souscrire sans accord explicite du fondateur.

## Format de sortie

Un tableau dans la conversation, une ligne par publication :

| Date (heure de Paris) | Réseau | Texte (brouillon) | Visuel à fournir | Statut |
|---|---|---|---|---|
| ... | Instagram | ... | photo du client, ou Higgsfield | à valider |

Statuts possibles : « à valider », « validé par le fondateur », « à revoir ». Aucune ligne n'est marquée « publié ».

## Vérifications avant de proposer le calendrier

- Un seul appel à l'action par publication.
- Aucune promesse de résultat.
- Aucune personne citée sans son accord.
- Aucun tiret long dans les textes.
