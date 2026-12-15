---
name: seo-exports-gratuits
description: "Équivalent gratuit des huit flux du paquet payant Open SEO (audit, mots-clés, positions, concurrents, liens, brief, visibilité IA, SEO contre publicité) à partir d'exports que le fondateur télécharge lui-même, sans connexion, sans clé et sans abonnement. Use when le fondateur partage un export de Search Console ou de GA4, ou demande des positions, des pages à corriger ou un brief SEO sans outil payant."
---

# SEO à partir d'exports gratuits

Ce skill couvre les flux que les skills gratuits `search-console-exports` (performances Search Console) et `mots-cles-concurrents` (mots-clés et concurrents) ne traitent pas : la visibilité dans les IA, le brief, le contrôle du SEO contre la publicité, et la grille des huit flux. Pour le reste, utiliser ces deux skills.

Aucune donnée n'est demandée à un compte : le fondateur exporte ou colle les fichiers lui-même.

## Exports à demander
- Search Console : Performances, onglets Pages et Requêtes, période de trois mois, en CSV (voir aussi `search-console-exports`).
- GA4 : rapport d'acquisition du trafic par source et par page de destination, en CSV ou en copie du tableau.
- Publicité (facultatif) : export des requêtes payées, seulement si le fondateur en a un.

Avant de coller un export, retirer toute donnée personnelle (adresses, identifiants d'utilisateur). Ces exports contiennent en général des données agrégées.

## Les huit flux
1. Audit : pages qui reçoivent des impressions mais peu de clics (titre et description à reprendre), pages dont les clics baissent sur la période.
2. Mots-clés : regrouper par intention (informer, comparer, acheter, local), puis garder ceux qui correspondent à une page existante ou à créer. Voir `mots-cles-concurrents`.
3. Positions : comparer deux périodes et lister les plus fortes hausses et baisses, avec la page concernée.
4. Concurrents : lister, à partir de recherches publiques, les pages qui occupent les premiers résultats sur les requêtes clés. Marquer « à vérifier » tout ce qui n'est pas visible publiquement.
5. Liens : aucune base de liens gratuite fiable. Le skill indique ce qu'il faut vérifier à la main et ne donne aucun nombre.
6. Brief : pour une page cible, titre, intention, sections et questions à traiter, à partir des requêtes réelles de l'export.
7. Visibilité IA : dans l'export GA4, repérer les visites venant de sources d'IA (par exemple chatgpt.com ou perplexity.ai) lorsqu'elles apparaissent. Sinon, écrire « aucune visite venant d'une IA n'apparaît dans l'export ».
8. SEO contre publicité : si un export publicitaire est fourni, repérer les requêtes payées alors que la page est déjà en tête. Sinon, ne rien affirmer.

## Règles de sortie
- Chaque chiffre vient d'un export fourni, avec son nom de fichier et sa période.
- Pas de score de difficulté ni de volume de recherche inventé : ces données ne sont pas dans un export gratuit.
- Une liste d'actions classée par gain probable, en trois niveaux : rapide, moyen, long terme.

## Limites
- Pas de données en direct : tout est daté par l'export.
- Ce skill ne se connecte à aucun compte et ne dépense rien. Les données en direct demandent le plan payant d'Open SEO (skill open-seo-* installé, statut 4 : non connecté).
