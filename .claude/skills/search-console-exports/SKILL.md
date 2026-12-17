---
name: search-console-exports
description: Analyse des exports Google Search Console (performances, requêtes, pages) que le fondateur télécharge lui-même, pour trouver les pages à corriger et les requêtes à gagner. Sans connexion à Search Console, sans clé, sans dépense. À utiliser quand le fondateur partage un export ou demande des positions, des clics ou des pages à corriger.
---

# Analyse des exports Search Console

Ce skill lit des chiffres que le fondateur a exportés lui-même depuis Google Search Console. Il ne se connecte à aucun compte, n'utilise aucune clé, ne dépense rien et ne modifie rien sur le site.

Version écrite par Maison Vitura. Elle remplace les serveurs MCP tiers, qui demandent un compte Google et des identifiants OAuth.

## Ce qu'il faut demander au fondateur

1. Ouvrir la page « Performances » de Search Console et utiliser le bouton d'export (tableur ou CSV).
2. Coller le tableau dans la conversation. Colonnes utiles : requêtes, pages, clics, impressions, CTR, position.
3. Dire la période (par exemple les 28 derniers jours) et les filtres éventuels (pays, appareil).

Ne jamais demander de mot de passe, d'identifiant ni de clé. Si le fondateur en donne un, le lui signaler et ne pas l'utiliser.

## Ce qu'il faut produire

- Au plus trois tableaux : pages à corriger (beaucoup d'impressions, peu de clics) ; requêtes en position 4 à 15 (proches de la première page) ; pages qui perdent des clics si deux périodes sont fournies.
- Au plus cinq actions, par ordre de priorité. Une seule à la fois si le fondateur le demande.
- Chaque chiffre vient du tableau fourni. Sinon, écrire « à vérifier ».

## Règles

- Aucun chiffre hors de l'export. Aucune prévision présentée comme certaine.
- Aucune donnée personnelle de visiteur : Search Console n'en fournit pas, mais retirer toute adresse qui apparaîtrait.
- Rien n'est modifié sur le site ni publié sans accord du fondateur (CLAUDE.md, règle 5).
- Coût : gratuit. Aucune étape payante.

## Limites

Sans export, pas d'analyse. Le connecteur direct à Search Console n'est pas branché.
